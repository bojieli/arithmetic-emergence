# Weak binding with the one/four source and the full free dispersion

**In a static comparison using the exact free bands, no choice of widths, coherent band amplitudes or finite-energy neutral tails binds at arbitrarily small positive action in d ≥ 4.** The bound is uniform over 0 < ε ≤ 1 for direct sums of twisted planes and commuting directions at each fixed d. The same comparison admits negative trials for every positive action in d = 3. A finite torus produces a false positive in every dimension if a negative energy shift is mistaken for localization.

This addresses the variational question behind sections 11–12 of the R179 article. The comparison combines a free Floquet energy with the current spatial interaction at a frozen neutral field. The full time-dependent rule has no demonstrated conservation law for this combination. A negative trial alone proves neither existence nor dynamical stability. The demand for binding at every weak action remains an additional assumption.

## Definition of the comparison

Work on infinite integer sites with a five-state counter. Let Uᵢ be unit translations with central commutators. For b ≥ 1 disjoint pairs of directions use unit or double twist modulo five. All other directions commute. In a nonzero counter harmonic the commutator of each pair is exp(2πik/5) with k nonzero. Include as many harmonics and spatial bands as desired. Denote the positive difference operator by

    Lⱼ = Σᵢ (2 − Uᵢʲ − Uᵢ⁻ʲ),     D₁₄ = .8 L₁ + .2 L₄.
    K = .20890894205034952,    σ = 3/d,    H = 1 + K − K ε²,
    L = σ(K ε² L₁ + H L₅),    γ = .032,     C = 12(1+K).

This continuation fixes total incident weight. Each fifth step preserves residues and counter. On a five-periodic transverse tile the fourth step is the inverse first step. This reproduces the transverse one/four density used in R183. Other choices of dimension extension may differ. Spatial integrals use εᵈ times the sum over visible sites, averaged over the counter. This keeps one coarse spacing ε per residue grid. For a volume convention (ε/5)ᵈ divide integrated energies and quoted action thresholds by 5ᵈ.

The free phase is defined below. Let Ω = θ(L)/(.8 ε). Use positive action amplitudes ψ with M=‖ψ‖₂². A sector's threshold Ω₀ is its lowest frequency. Put T=Σ ⟨ψ,(Ω−Ω₀)ψ⟩. Subtracting each harmonic's own minimum allows the most favorable comparison for separately retained harmonic populations. The obstruction also holds relative to the single global threshold. It assumes neither a separately conserved upper-band population nor cancellation of opposite temporal signs in M.

Write w for the charged free field reconstructed at any one tick from these amplitudes, with normalization below. For a static real neutral profile φ define S=(1−L/C)φ and N²=⟨φ,Lφ⟩/ε². Include the current saturation B(S)=S/√(1+S²). Use the bond density

    m(v)(x) = (σK/2) Σᵢ,±  .8 |(Uᵢ^±¹−1)v|² + .2 |(Uᵢ^±⁴−1)v|²  (`x`),
    ∫m(v) = σK ⟨v,D₁₄v⟩.
    E = T + N²/2 + ε² ∫ S⁶/6 − γ ∫ B(S) m(w+S).

Here φ is expressed in physical frozen field units, absorbing the tick's scalar carrier factor. This choice copies the static spatial terms and uses the exact free positive-frequency kinetic term. It is a specified diagnostic. The sextic can be given any nonnegative coefficient for the lower bound. Neutral tails are allowed in the closure of compactly supported profiles in gradient norm with finite sextic energy, including the usual decaying Coulomb tails. A constant boundary bias is excluded. The bound also holds under averaging the displayed comparison over free ticks.

## Controlling every free band

Let r=1+.04(.2 log(84.79318771573914)−.8). The ideal tuned diagonal transfer entries repeat a,c,c,a with a=1+r−.04λ and c=1+1/r−.04λ. The reciprocal form keeps the zero-frequency tuning exact. For u=.04λ,

    P = 2−2cosθ = u(a+c−2+u)(a+c+ac),
    θ = 2 asin(√P/2),
    √λ θ′ = .08(a+c) / [ √(P/λ) √(1−(a−c)²/(ac−2)²) ].

All spectra lie in [0,C]. There ac−2 ≥ .01562, |a−c|/(ac−2)<.451, .275 < P/λ < .641 and 2.839 < a+c < 4.001 by endpoint substitution and monotonicity. Hence .28 < √λ θ′ < .70.

For one plane, Fourier reduction yields a five-site ring with diagonal 4−2cos(y+2πkj/5) and hopping −exp(ix) plus its adjoint. Taking absolute values in the Rayleigh quotient removes x without increasing energy. Discrete Fourier transformation interchanges the two shifts up to permutation and inversion, so y can also be removed. At zero twists the lowest values are 1.033552011 and 1.381966011 for |k|=1,2. For rigorous bounds take positive vectors (1,.49,.14,.14,.49) and (1,.30,.23,.23,.30) respectively. Each component of Lv exceeds v and each Rayleigh quotient is below 1.4. Positivity of the lowest eigenvector gives 1 < gap < 1.4. Gaps add across planes. Their sum g is attained together with L₅=0. Thus

    m₀² = σK g ∈ [σK,.44],     Y² = σ H L₅ / ε²,
    λ/ε² ≥ m₀²+Y²,     Ω−Ω₀ ≥ .7 (√(m₀²+Y²)−m₀).

Use simultaneous spectral coordinates since L₅ is central. For Y≤3 the last expression exceeds .18 Y² when Y is nonzero. For Y>3 it exceeds 1.68.

For a free temporal mode with amplitudes u₀=1, u₋₁=z, Im z>0, the action per unit initial field squared is Im z/(.2ε). Differentiating the four-site Hermitian temporal eigenproblem in its boundary phase gives θ′=.08 mean(|uⱼ|²)/Im z. Equivalently the derivative of its boundary terms equals 2 Im z, while the diagonal derivative equals .04 λ′ Σ|uⱼ|². The mean squared reconstruction multiplier is therefore 2.5 ε θ′. An individual tick costs at most a factor four, and taking √2 times the real part costs at most another factor two. We can use the following squared norm bounds for the reconstruction on each spectral range,

    R² ≤ 8·2.5 ε θ′ ≤ 14/√(m₀²+Y²).
    R²_low ≤ R₀² = 14/√(σK),       R²_high ≤ 14/3.

The real reconstruction obeys the same bounds after applying a fifth difference. These estimates include coherent superpositions by orthogonality before real projection. They do not replace the interacting dynamics by a unitary evolution.

## A bound independent of shape

The counter average cancels all cross terms of the neutral and charged differences. The neutral part has ∫m(S) ≤ 4N² from L₄ ≤ 16L₁ and contraction of 1−L/C. Saturation |B|≤1 leaves at least .372 N². For the charged field split w at Y=3. The elementary inequality |x+y|²≤2|x|²+2|y|² permits arbitrary interference. Since D₁₄≤4d, the absolute high contribution is bounded by

    2γ·12K·(14/3) M_high ≤ .45 T_high.

This is the ultraviolet step. Using a quadratic long-wave kinetic term at all momenta would bypass it.

For clarity the remaining estimates use D for the forward gradient on the fifth-step grids divided by ε. Let p=2d/(d−2). For amplitudes on one grid,

    ‖f‖ₚ ≤ C_d ‖Df‖₂,      C_d=2(d−1)/[(d−2)√d].

One proof bounds a nonnegative function along each axis by half its total variation along that line. Multiply the d bounds, take power 1/(d−1), and sum by repeated Hölder (the coordinate projection inequality). This gives ‖v‖_{d/(d−1)} ≤ ½ ∏ᵢ ‖Dᵢv‖₁^(1/d). Apply it to v=|f|^α, α=2(d−1)/(d−2), bound the two endpoint derivatives by α times the sum of endpoint powers α−1 and use Cauchy–Schwarz. Since 2(α−1)=p, cancel the common norm and use the arithmetic mean of the squared directional gradients. For counter vectors use their pointwise root-mean-square norm. Sum over the separate residue grids using ℓᵖ≤ℓ².

The low component has Fourier support in a fixed physical cube. In cycles per unit length, |D(ξ)| ≥ 4|ξ|∞ in the coarse Brillouin zone. Thus |ξ|∞≤3/(4√σ) on Y≤3. Fourier inversion and Cauchy–Schwarz with weight |D| give

    ‖f_low‖∞ ≤ √[d/(d−2)] (1.5/√σ)^((d−2)/2) ‖Df_low‖₂.

Indeed the squared factor bounds the integral of 1/(16|ξ|∞²) over that cube, even with a spare factor four. This estimate holds for vectors as well. Interpolate the p and infinity bounds with weight 2/(d−2) on the p bound. For d≥4,

    ‖f_low‖_d ≤ C_d B_d ‖Df_low‖₂,
    B_d = (1.5/√σ)^((d−4)/2) [√(d/(d−2))/C_d]^((d−4)/(d−2)).

Now ‖S‖ₚ ≤ C_d N/√σ. The averaging filter is a convex combination of unitary shifts in position space and contracts every scalar p norm. Each shifted charged difference has 2 and d norms at most twice those for w_low. Apply Hölder with exponents p,2,d to |S| times the squared difference, using |B|≤|S|. With ‖w_low‖₂ ≤ R₀√M and ‖Dw_low‖₂ ≤ R₀√[T_low/(.18σ)] we get

    G_d = 2γ·12K R₀² C_d² B_d / (σ√.18),
    E ≥ .55 T + .372 N² − G_d √M N √T.

Consequently strict negative energy requires M > 4·.55·.372 / G_d². Conservative sufficient no-binding ceilings are 5.08×10⁻⁴ in d=4, 3.19×10⁻⁴ in d=5 and 1.30×10⁻⁴ in d=6 in the stated convention. These are lower bounds on the onset action. They are not predictions of its value. No optimization over ellipsoids, tails or internal amplitudes can evade this inequality in its stated domain.

## Matching three-dimensional trial and the finite-volume trap

At fixed ε take a periodic lowest magnetic eigenvector times a normalized smooth compact envelope of width R and action M. Use a neutral test field A M/R supported on a wider region, constant on the charged support and its fixed-width bond halo, with smooth cutoff on scale R. For the action vector, the free spatial expectation above threshold is O(M/R²) by expanding the bond squares and using the carrier eigenvalue equation. The frequency is Lipschitz on the charged spectrum at fixed ε, so T=O(M/R²). The free reconstruction at tick zero approaches a nonzero constant times the carrier-envelope product in relative L² by continuity of its multiplier at the gap. Hence the weighted charged bond integral has a positive leading coefficient because D₁₄ equals L₁ on the periodic carrier. The neutral averaging filter preserves the plateau. With positive constants depending on ε and the test shapes this gives

    E ≤ O(M/R²) + (c₁ A² − c₂ A + o(1)) M²/R + O(A⁶ M⁶/R³).

Choose A small and then R large. This is a negative trial for every M>0. It is an upper bound at fixed ε with no claim of uniform formation time.

On a periodic box of volume V a plane ground state filling the box instead has T=0. The constant neutral mode φ=t costs no gradient. At tick zero a normalized single charged mode gives

    E = V ε² t⁶/6 − Q M t/√(1+t²),     Q = γσK g·.2 ε/Im z > 0.

Taking t=(QM/(Vε²))^(1/5) makes E negative for sufficiently small M in any dimension, with leading shift −(5/6)(QM)^(6/5)(Vε²)^(−1/5). This is a delocalized state. Its shift vanishes as V increases. The infinite-space gradient inequality fails for constants on a torus. This control is one reason to measure the volume dependence of any claimed weak binding.

## Replay and checks

Run `sh replay.sh` with Python 3 and a system LAPACK supplying zheev_. The files are self-contained. The exact transfer product over 10,000 eigenvalue arguments agreed with the closed phase and scaled derivative to 4.7×10⁻¹⁴ and 1.5×10⁻¹² respectively. Across 32,000 magnetic samples in d=4,5,6,9,10 at ε=1,1/8,1/32,1/128 the smallest low kinetic ratio was .2791 and the largest high interaction fraction bound was .1735. These samples check the inequalities and do not establish their extrema. The torus trials use side lengths of 40 or 80 sites at ε=1/8. At M=.0001 in d=4 their energies are −4.49×10⁻⁸ and −2.58×10⁻⁸. The output checksum is platform-specific.

This analysis leaves open time-dependent resonances, bias from a prescribed background, charged architectures with degenerate flat directions beyond the specified direct sums, signed-action constraints, and genuinely nonlinear bound objects without a negative static energy. A next microscopic check should remove or separately monitor the neutral mean, enlarge every direction together, and compare the residual localization and frequency shift with the explicit volume law above.
