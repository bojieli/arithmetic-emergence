# R316. Small-angle error, stability and stress anisotropy

A stable local change to the scalar quadratic form can move the angular scale where perturbative response loses accuracy from order 1/n to 1/n³. This conclusion requires a second independent choice for oblique waves, the spatial stress. No exact relativistic symmetry or nonlinear gravitational equation follows from these tests.

## Model and coefficients

Keep the R250 four-tick transfer, κ=0.20890894205034952, B=1+κ, k=κ/n², J=B−k, A=J+k/25, h=.2/n and H=4h. For one-step spatial phase p let y=5p, tᵢ=4sin²(yᵢ/2), zᵢ=sin² yᵢ. Use

    λ = k L₁ + J Σ tᵢ Fᵢ
    Fᵢ = 1 + a zᵢ − b(zⱼ+zₖ) + l tᵢ zᵢ − d(zⱼ²+zₖ²) + e zⱼ zₖ.

Here j,k index the two remaining axes, and L₁ is the unaltered short graph Laplacian. Fifth powers of translation commute with the entire five-counter algebra. Thus the correction is scalar on each magnetic cell and preserves the charged eigenvectors and the gaps at zero momentum.

Let m=2+η+1/η with η from R250. Set u=λ/25 and Q=(m−2−u)(2m−(m+2)u+u²), with Qⱼ its polynomial coefficients. The exact four-tick angle satisfies 2(1−cos θ)=uQ. Expansion gives

    θ² = .64 D λ (1 + bₜ λ + cₜ λ² + …), D=Q₀/16
    bₜ = (Q₁/Q₀+Q₀/12)/25 = .00333398218…
    cₜ = (Q₂/Q₀+Q₁/6+Q₀²/90)/625 = .00001782425…

To cancel the fourth and sixth degree terms for neutral waves everywhere near zero, set

    b=bₜ A²/J,   a=1/12+k/(7500 J)−b,   U=(2bₜ²−cₜ)A³/J,
    l=5a/12−1/360−k/(360·5⁶ J)+U,   d=5b/12−3U,   e=2U.

Indeed for Y=Σ yᵢ² the Taylor coefficients of λ are A Y−bₜ A² Y²+(2bₜ²−cₜ)A³ Y³ through degree six. In R304 coordinates s=cn y with c²=BD, ω=θ/H, this yields ω²=(A/B)|s|²+O(n⁻⁶|s|⁸). The common speed shift cancels from the collinear mismatch. The mixed fourth degree control drops l,d,e. The axis control also drops b after computing a, retaining a positive cross term in ω². The baseline drops all five coefficients.

## Why the spatial and temporal rules remain stable

For n≥1, 1≤J≤B, J≤A≤B. Substitution gives .00333<b<.00488, .0784<a<.0801, .029<l<.031, 0<d<.0021 and 0<e<.000016 in the sixth degree rule. The mixed construction has the finite positive decomposition

    Fᵢ = 1−2b−2d + a zᵢ + l tᵢ zᵢ
         + Σⱼ≠ᵢ [(b+d)cos² yⱼ + d cos² yⱼ sin² yⱼ] + e zⱼ zₖ.

Multiply each factor by the fifth difference in direction i. Sines and cosines are centered differences and averages, so every contribution is a squared local stencil with nonnegative weight. The complete scalar operator reaches at most 25 one-step hops in Manhattan distance. Since e zⱼ zₖ≤b(zⱼ+zₖ),

    tᵢ Fᵢ ≤ tᵢ + (a+l tᵢ)tᵢ²(4−tᵢ)/4 ≤ 4

by 4a+16l<1. The short operator lies in [0,12]. Hence all λ lie in [0,12B], and the neutral checker at all π still attains the ceiling. The constant is the only zero mode on the connected graph for k>0. The derivative of uQ is 2(m−2u)(m−2−mu+u²)>0 on this interval. At the ceiling cos θ=−.999902716596. Thus all positive modes have real Floquet angle strictly between zero and π. The zero mode retains its free drift. The canonical free feature density uses z=cos θ and scales each spatial feature by √[(1−z²)/λ], giving unit total squared norm. The matched canonical metric factor is Gᵢ²=.02 Q [k+J Fᵢ(1+2cos pᵢ+2cos 2pᵢ)²]/8. The full stress, sideband vertex and external polarizations use the changed spatial features and metric.

Two limitations follow from the checker. For a nonnegative pair-spring dispersion 2Σ wᵣ(1−cos(r·p)), let Mⱼ=Σ wᵣ r₁ʲ along an axis. Quartic cancellation requires M₄=12 bₜ M₂². Cauchy implies Σ wᵣ≥1/(12bₜ)≈25, excluding zero-length springs. Its Brillouin-zone mean is then at least 49.99. By continuity from λ=0 it passes λ=14.6, where cos θ<−1. Positive sums of higher differences evade this bound. Also, for any finite scalar stencil with these low slopes the polynomial cos θ in λ is periodic and analytic in p. Exact linearity on an axial interval would imply equality with cos(4√(AD) p₁) everywhere, impossible since 4√(AD) lies between 4.016 and 4.399. This argument concerns the specified transfer and a scalar trigonometric polynomial.

## Measured response

Use R305 with incoming magnitude .6, radiation .4, opening α and transverse plus polarization. The sideband coefficient is V=(h:F)/den. Here h is the polarization, F the matter vertex and den the R304 four-tick scalar denominator at the sum frequency. Its continuum denominator is −.96 sin²(α/2). At n=128 and α=.2/n on axis, V/V_cont was .16892426 baseline, .99988277 mixed and 1.00000286 sixth. For zero initial response at T=25.6 n² the relative complex errors were .29866, 8.57×10⁻⁶ and 4.20×10⁻⁶ using the two-root solution in angles.py. At α=.2/n² the sixth axial ratio was .99997057 using an independent 60-digit gap.

The exact collinear mismatch is asymptotic to −C/n^(2j). Taylor expansion in transition.py gives (j,C)=(1,.04723062), (2,.01889008), (3,.00507346) respectively. At α=.2/nʲ the continuum to discrete denominator ratios approach .0096/(.0096+C), or .168923, .336959 and .654242. Independent decimal arithmetic through n=2048 confirms these limits. Double precision fails at the narrowest angles. The sixth rule delays the defect and still fails to resolve all angular scales.

At n=128 the axis-only control reached 1.000494 and 1.000444 times the neutral low speed on neutral and charged samples respectively. No excess appeared in the mixed or sixth sweeps of 10,500 modes at each of six resolutions. This sampling cannot certify a global causal bound. The sixth maximum free feature norm error was below 7×10⁻¹⁶ and metric identity error below 3.2×10⁻¹⁵. Replaying the 192 R304 cases per resolution with its added contacts and cubic tensor action gave maximum normalized divergence 5.71×10⁻⁶ for radiation and 1.06×10⁻⁵ for two matter sources at n=128, consistent with n⁻² convergence. This is a perturbative consistency check. No nonlinear trajectory or exact interacting constraint propagation was tested.

## Why the oblique numerator matters

For propagation along (1,2,3)/√14 at n=128 and α=.2/n the sixth denominator ratio is 1.000023, yet the first-arm V ratio is .868257. The two orthogonal offsets give opposite continuum signs. Taking half the difference removes the common leading error, yielding 1.000091. At α=.2/n² the individual numerator ratios become −2154 and +2156 after normalization by each arm's signed continuum prediction. The difference alone is a weak test of the source.

Write d for canonical transfer, Xv=d_space×v and Cᵢⱼ=Σᵣ Re(Jᵣᵢ Jᵣⱼ*)/(H² GᵢGⱼ)−δᵢⱼ for the spatial feature Gram correction from core.delta excluding its first row. Suppress the common form factor and filter. The old Gram contribution to a transverse traceless contraction is −d₀² h:C/4. Add only

    ΔT_space = −X C Xᵀ/4,   ΔT⁰μ=0.

This is transverse for every transfer and leaves the density and temporal flux unchanged. In the two-dimensional transverse plane XᵀhX=−|d_space|² h, giving exact cancellation on the null shell. The remaining Gram contraction is proportional to the transfer virtuality. The identity is for individual shell vertices. Off-shell time interpolation must be tested separately. This is an extra choice of stress with the existing momentum-dependent normalization. Strict locality of the resulting full vertex is not established.

The scalar current also simplifies. Through order n⁻² the neutral symbol 4sin²(θ/2)/H² is a polynomial linear plus quadratic in |s|². In the two reversed coordinate paths for its divided difference the mean of the before and after squared norms, averaged across paths, equals the global endpoint mean. Thus the spatial current in canonical units is proportional to (qᵢ²−pᵢ²)/dᵢ to this order. The factors sin(yᵢ/2)/(yᵢ/2) and √Fᵢ cancel their axis-dependent terms through order n⁻² because a+b=1/12+O(n⁻²). For fixed collinear momenta the current transverse component is therefore O(n⁻⁴), with zero components interpreted by continuity. Its transverse stress is quadratic in that component.

In curlcheck.py the worst divergence was 2.83×10⁻²⁰ or less and the unnormalized Gram identity residual below 4.4×10⁻¹⁸ across both polarizations, three charges and four directions. The largest neutral collinear transverse current dropped from 1.95×10⁻⁹ at n=16 to 4.54×10⁻¹³ at n=128. The full collinear off-shell transverse contraction dropped from 1.69×10⁻¹⁰ at n=4 to 2.73×10⁻¹⁵ at n=16 before reaching roundoff. For (1,2,3) at n=128, α=.2/n², the corrected arm numerator ratios were .9999798 and .9999820, and the V difference ratio .9999976. The modified Ward maxima were 5.69×10⁻⁶ and 1.05×10⁻⁵. The control repairs these directional tests without establishing angle-uniform convergence. An earlier indexing bug passed temporal coordinates into a spatial divided difference. That invalid implementation and output remain in wrong_index.py and wrong_index.txt for audit.

## Replay

Run ./replay.sh here with the R250 and R304 dependencies available. The three protocols record sequential hypotheses. Output checksums compare floating-point text on the original machine. Different math libraries may change final digits. Each model runs in its own process. From this directory use STENCIL=sixth and import stencil first. For the optional spatial correction import curl and call curl.install() before evaluating any vertices. Access the metric via stencil.metric or lattice.metric since experiment.metric retains its original import binding. Earlier experiments are unchanged.
