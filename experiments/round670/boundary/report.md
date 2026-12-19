# R670 · How a massless tail balances the sign-sector force

**The sign-sector obstruction in [R667](../../round667/mixing/report.md) does not exclude periodic localized matter in three dimensions.** A finite-energy periodic object at nonzero vacuum amplitude ρ requires a positive mean-sign charge Q=E/ρ. Its time-averaged scalar monopole falls as −Q/(4πr). Every nonstatic harmonic of its projected nonlinear source must also vanish on its spatial light sphere. This gives a conditional exclusion test for infinite-spectrum solutions, but the archived approximate clocks show strong cancellations in precisely that test.

The canonical charge-energy relation and the absence of periodic finite-energy matter with a faster than Coulomb tail were established in [R405](../../round405/) and [R419](../../round419/math/verify.md). Below the proof uses finite energy and cutoffs without assuming an exterior series or a bounded whole-space dilation moment. The sign-specific results include monotone enclosed charge, two pointwise time-dependent formulas, a source-size condition and a numerical check on [R466](../../round466/native/report.md).

## The positive source

Use the smooth canonical original equations on ℝ³ with one period P in time, real classical fields, finite energy over a period, and X tending uniformly to ρs at spatial infinity, with ρ>0 and fixed residue signs s. Require uᵢ=sᵢXᵢ≥0 throughout. Write the cell average as ⟨·⟩, m=⟨u⟩ and M=L/8 on the N connected graph residues. A bar denotes temporal average. Then

    (Δ−∂ₜ²)m = F,
    F = Σ_edges (uᵢ−uⱼ)²(uᵢ+uⱼ)/(16N) ≥ 0,
    V = Σ_edges (uᵢ−uⱼ)²(uᵢ+uⱼ)²/(64N).

Each unit undirected edge is counted once, including multiplicity. This is the contraction in R667. Outside a large ball uᵢ+uⱼ≥ρ so F≤4V/ρ. Interior continuity gives F integrable on one period times space. This relies on ρ>0. Inside a finite ball,

    Q(R) = ∫_{|x|<R} bar F = ∮_{|x|=R} ∂ᵣ bar m.

This flux is a scalar gradient flux, **not outgoing energy**. Q(R) increases to Q. About any fixed center, the sphere mean m₀ of bar m satisfies

    ρ−m₀(R) = ∫_R^∞ Q(r)/(4πr²) dr = Q/(4πR) + o(1/R).

The result is for angular means. Integrability alone does not give an angle-uniform asymptotic expansion. With no outer flux Q=0, the positive source vanishes and all uᵢ agree. The periodic finite-energy free wave is constant. In particular, a compact or faster-decaying mean perturbation rules out nontrivial periodicity.

## Finite-energy charge identity

Let T,G,U denote whole-space integrals of the time-averaged kinetic, gradient and potential densities with their usual factors of 1/2 on the derivative terms. Multiply the momentum balance by x times a smooth cutoff supported in radius 2R, equal to one through R. Period averaging removes the time derivative on that bounded region. The cutoff derivative times x is bounded and the stresses are bounded by a constant times the energy density. The shell error goes to zero. Thus

    3T−G−3U=0.

Now contract the equation with X−ρs times the same cutoff. The quartic Euler identity gives

    2T−2G = 4U−ρQ.

For the boundary error, the spacetime L² norm of (X−ρs)/R on the shell is bounded by a constant times the spacetime L² norm of the gradient outside R. Indeed integrate the radial derivative from infinity and use Cauchy–Schwarz with weight r², giving a pointwise squared bound r⁻¹∫ᵣ^∞ t²|∂ₜ X(t n)|²dt with t here a radial variable. Multiplication by the shell gradient norm sends the error to zero. Neither X−ρs in global L² nor convergence of ∫X·X_t is required.

Combining the identities yields

    E=T+G+U=ρQ=2U+4G/3,
    ∫ mean_t Σ_edges [ (uᵢ−uⱼ)²(uᵢ+uⱼ)/(16N) ] [ρ−(uᵢ+uⱼ)/2] = 4G/3.

The latter integral is spatial with the bracketed factors multiplied inside the temporal average. The charge-weighted deficit must be positive for any nonconstant solution. The energy identity also works in a sign-crossing core, with signed F formed using u=sX, but the positivity statements need the sign restriction. If ρ=0, testing directly with X gives 2T−2G=4U and hence E=0, without requiring F integrable.

The cutoff argument extends to constant positive inertia and constant positive gradient matrices, using their forms in T and G. For isotropic space with internal stiffness B the static flux then uses ⟨s,B∂ᵣX⟩. The scalar wave and light-sphere arguments below use canonical propagation.

## A time-resolved obstruction

For each center x, both signs of propagation obey the same identity

    ρ−m(x,t) = ∫ F(x+y,t±|y|)/(4π|y|) d³y.

To see this set v(r,t)=r times the sphere average of ρ−m around x. Then v_tt−v_rr=r F₀(r,t), v(0,t)=0. Integrating the radial characteristic from the center to R gives

    ρ−m(x,t) = (v_r∓v_t)(R,t±R) + ∫₀ᴿ r F₀(r,t±r) dr.

The first term vanishes in time L² along a sequence R→∞. The unweighted sphere-average deficit goes to zero by the boundary condition, and the squared time norms of R times its radial and temporal derivatives are integrable in R by energy. Periodic time shifts preserve the norm. Positivity makes the integrals monotone, so the formula holds almost everywhere in t at each center. In particular **m≤ρ everywhere** by continuity. Equality at both propagation signs excludes a deficit supported by a freely added periodic incoming wave. In the identity v_r∓v_t uses the upper minus sign for t+R.

For a directional test, take Fourier coefficients Fₙ with time convention exp(−inωt), ω=2π/P. Every n≠0 requires

    ∫ exp(−inω d·x) Fₙ(x) d³x = 0       for every unit vector d.

Indeed mₙ is spatially L² by finite kinetic energy and solves (Δ+n²ω²)mₙ=Fₙ. Since Fₙ is integrable its Fourier transform is continuous. A nonzero value on the sphere would force a nonintegrable squared pole for mₙ. Equivalently, for Q>0, the spacetime probability measure F dx dt/(PQ) projects to uniform phase for t−d·x modulo P in every direction. A source concentrated in a proper subinterval of one such projected phase is impossible. The argument needs no finite harmonic cutoff.

Averaging the directional condition gives a spherical sinc kernel for any source geometry. If the second moment about a chosen center exists, |Fₙ|≤bar F and 1−sinc z≤z²/6 yield

    R_rms² = ∫ r² bar F / Q ≥ 6 |∫ Fₙ| / [Q(nω)²].

This bounds the size required for a measured total source modulation. It can be very weak. A coherent fixed-phase Fₙ of one sign supported entirely inside r<π/(|n|ω) also fails the sinc test. No such phase coherence follows just from F≥0.

In fact positivity alone cannot give a scalar radiation no-go. Take a trial radial mean field

    m=1−.3/√(1+r²)+.01 exp(−r²) cos(kt),   k=1 or 2.

Its scalar source is .9/(1+r²)^(5/2)+.01(4r²−6+k²)exp(−r²)cos(kt). It is positive since (1+z)^(5/2) exp(−z) (4z+6) is bounded by 6(1+z)^(7/2) exp(−z), whose maximum is below 40 for z≥0. Its oscillatory light-shell integral is exactly zero by construction. This solves the scalar sourced equation only. It supplies no self-consistent orig field configuration.

## Saved-profile tests

The R466 profiles contain radial rotation coefficients through N_h=4. Reconstruct the time average using 6N_h+1 phase samples and the actual modulo-five interaction. The cell reduction is exact on the prepared subspace. Check source harmonics against the independent complex polynomial convolution from R466. The reported X minimum is a conservative triangle bound at the sampled radii, valid for all phases of that reconstruction. Use the original .25 grid with radii .125 to 499.875 and include the exterior static monopole gradient energy 2πA²/500, A=499.875(1−m₀(499.875)). Ignore exterior higher modes. The archived outgoing coefficients would not define a global finite-energy standing object if extended unchanged.

| ω | X lower bound | 4πA | Integrated source Q | Energy | Source RMS radius |
|---|---:|---:|---:|---:|---:|
| .394591845 | .674 | 18.253785 | 18.253785 | 18.253870 | 21.07 |
| .407 | .875 | 11.418417 | 11.418417 | 11.418426 | 32.66 |
| .4089 | .903 | 10.008105 | 10.008105 | 10.008119 | 36.86 |
| .412 | .948 | 7.228670 | 7.228670 | 7.228672 | 49.32 |
| .414 | .977 | 4.767918 | 4.767918 | 4.767918 | 72.84 |

All five mean profiles increased radially. The worst normalized discrepancy between the enclosed source and 4πr² times the midpoint difference was 2.55×10⁻⁵. The central DC Green integral reproduced the reconstructed center within 2.26×10⁻⁶. The weighted deficit identity closed within 4.11×10⁻⁶ of Q. These are related balance checks on the same preparation. The DC Poisson equation and 1/r boundary were imposed by the construction.

The first allowed nonstatic mean harmonic is n=5. The four-harmonic ansatz has no such field coefficient but does supply F₅. Below, the center requirement is |∫r cos(5ωr) F₅(r) dr|, the magnitude of the complex coefficient demanded by the half-sum of the retarded and advanced formulas if this source were exact. The real sinusoid amplitude would be twice the coefficient magnitude. Use cubic interpolation at .0625 spacing.

| ω | Integrated F₅ magnitude | Light-shell magnitude | Required central coefficient | Radius lower bound |
|---|---:|---:|---:|---:|
| .394591845 | .06284 | 2.85×10⁻¹⁵ | 2.76×10⁻⁶ | .07284 |
| .407 | .006051 | 3.40×10⁻¹⁸ | 5.77×10⁻⁸ | .02771 |
| .4089 | .002977 | 2.50×10⁻¹⁸ | 2.34×10⁻⁸ | .02066 |
| .412 | .0004625 | 5.15×10⁻²⁰ | 1.63×10⁻⁹ | .00951 |
| .414 | .00003473 | 3.61×10⁻²² | 4.07×10⁻¹¹ | .00319 |

The inequalities are easily met. The strongest profile's n=5 light-shell estimate changes from 2.78×10⁻¹⁷ to 2.85×10⁻¹⁵ on interpolated quadrature. The integrated absolute shell contributions total .00215. Such cancellation prevents a reliable nonzero radiation claim. The central coefficient for the same profile moves from 2.73×10⁻⁶ to 2.76×10⁻⁶, surviving a cosine-squared taper on higher harmonics over 200–280. At harmonic truncations 2 and 3 its coarse estimates were .675×10⁻⁶ and 2.58×10⁻⁶. This measures an omitted forced response of the approximate source. Adding higher harmonics changes the source itself. It is not a prediction of radiative loss. Other counter-active open channels remain independent obstacles.

The [finite-spectrum exclusion](../../round406/audit/report.md) already rules out exact periodicity of any of these truncated fields. The stronger question of a finite-energy infinite-spectrum orig object with the necessary massless tail remains open here.

Run `sh replay.sh` for balance checks (`results.txt`), taper and harmonic controls (`table.txt`), time-resolved projections (`shell.txt`) and the scalar example (`control.txt`). All tests use archived CPU-readable profiles.
