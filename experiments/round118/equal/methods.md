# Common derivative, mode mixing and stability

## Background and notation

The [main comparison](report.md) uses the [R117 geometry](../../round117/species/methods.md). Visible coordinates are X,Y,W and z is the counter modulo five. Each Y step adds the X coordinate to z. A positive Laplacian L weights short hops by κ₀ε² and fifth hops by 1+κ₀−κ₀ε². The time and length assigned to one tick and site are .2ε. The centered difference uses microscopic squared step τ=.04. The ordinary force is F(u)=u(−1+.2 log|u|) and the checker sign σ reverses at every odd-length hop. Write C=12(1+κ₀), P for the counter mean and Q=I−P. The map A=Q+TP with T=I−L/C is symmetric and commutes with L. The symbol A below always denotes this filter. The carrier amplitudes are denoted U and V.

At zero mean the checker follows amplitudes U,V,−V,−U and their negatives over eight ticks. The exact tuning uses b=V/U and η=1+τF′(U) satisfying

    b + 2 − 1/b + log(b)/125 = 0,   η − 1/η + log(b)/125 = 0,
    C = 25(η−b)−.2,    U = exp[5(1+C+25(b−1))].

The mean in site units is μ=εφ. We use the periodic reference with mean samples v,w,w,v and checker samples a,d,−d,−a followed by checker sign reversal. The mean repeats after four ticks. Let f₀,g₀ denote the half sum and half difference of F(v±a), with f₁,g₁ defined by F(w±d). The equations for a,d,v,w and the uniform external acceleration J are

    v+w=2μ,    50(w−v)=f₀−f₁,
    25(d−a)+Ca=g₀,    25(a−3d)+Cd=g₁,
    J=−(f₀+f₁)/2.

The added interaction vanishes for this background since Au is spatially uniform. Its continuation near zero mean exists by the implicit function theorem. The mean derivative in the first equation after substituting w=2μ−v is −100−F′(U)−F′(V). The determinant of the checker pair is about 14.1573. Both are nonzero. Oddness of F gives v,w odd and a,d even in μ. Their leading mean coefficients are gₐ=2/(1+η), gᵦ=ηgₐ. [model.py](model.py) applies a Newton solve in 64-digit decimal arithmetic with equation residuals below 10⁻⁵³ for each actually used mean. The reference is a forced orbit. This study does not describe spontaneous growth in an undriven world.

## Differentiating the potential

Use u for the site vector. At arbitrary u write m=Au, S=TPu and

    Mᵢ(m) = ½ Σⱼ Kᵢⱼ(mᵢ−mⱼ)²,
    ΔV = −γ Σᵢ bε(Sᵢ) Mᵢ(m),    bε(S) = S/√(ε²+S²).

The added acceleration is

    γ TP[bε′(S)M(m)] + γ A h,
    hᵢ = Σⱼ Kᵢⱼ[bε(Sᵢ)+bε(Sⱼ)] (mᵢ−mⱼ).

Both coefficients Kᵢⱼ and the two linear filters are symmetric. At the homogeneous checker, m and S are the same constant s on each time slice. All bond differences vanish, including the first variation of M. The acceleration derivative therefore reduces to 2γ bε(s) ALA. [hessian.py](hessian.py) checks the quadratic form by central differences of the bond energy on a 10×10×12×5 lattice, using randomly generated charged and neutral directions and ε=1,1/32,1/1024. At s=.31ε the six extrapolated errors were less than 6.96 × 10⁻¹⁰ relative. This is a position-space test independent of the dispersion formula.

Define f(λ)=1 for charged modes and f(λ)=(1−λ/C)² for neutral modes. The Hessian has eigenvalue 2γ bε(s) λ f(λ). The original on-site potential supplies the remaining mixing.

## Transfer and frequency identification

Let ψ be an eigenfunction of L with eigenvalue λ. Its checker partner σψ has eigenvalue C−λ. For a slice with mean s and checker amplitude u, put dₙ=[F′(s+u)+F′(s−u)]/2 and eₙ=[F′(s+u)−F′(s−u)]/2. A single centered update in the paired coordinates (current and previous ψ amplitudes, current and previous σψ amplitudes) has 2×2 blocks

    Uₙ(t) = [[2+τ(dₙ−t+2γ bε(s)t f(t)), −1],[1,0]],
    Xₙ = [[τeₙ,0],[0,0]],
    Mₙ = [[Uₙ(λ), Xₙ],[Xₙ,Uₙ(C−λ)]].

The four-step closure is M=diag(I,−I) M₃M₂M₁M₀. The sign reversal is needed because the off-diagonal coefficient changes sign after four ticks. The eight-step map is M². Both are symplectic in the two canonical coordinate pairs. The reciprocal trace roots are z±=m±√Δ with

    m = tr(M)/2,    Δ = [tr(M²)+4]/2 − m².

The two frequencies are real and separated if Δ>0 and both roots are strictly inside (−2,2). At the endpoints additional tests are required. No equality endpoints entered the finite-bias scan. For stable cases we select the root closer to the trace of the first diagonal block of M. This choice uses endpoint mode character. A sign change of tr(M₁₁)−m relative to the vacuum indicates that continuing a fixed branch can be ambiguous. The data mark all such cases. A stable endpoint does not imply a stable path from vacuum.

At μ=0 set x=1+η−τλ, y=1+1/η−τλ and D(λ)=2+x²y²−(x+y)². Then M has traces D(λ) and −D(C−λ). The ordinary angular frequency is H=θ/(.8ε), θ=arccos[D(λ)/2]. For an isolated branch an off-diagonal perturbation cannot shift its eigenvalue at first order. Differentiating D with respect to φ at zero gives

    −∂φ H/(γH) = f(λ) R(λ),
    R(λ) = 2τλ[xy(gₐy+gᵦx)−2(x+y)] / (θ sin θ).

The analytic extension gives R(0)=1.000006179461. A bounded macroscopic momentum gives λ=O(ε²), so both f and R approach their values at zero. The neutral suppression is a squared filter even at matched λ. For the vacuum massless wave the quoted derivative is the limit from nonzero momentum. At λ=0 the vacuum frequency vanishes and its fractional derivative is undefined.

[scan.py](scan.py) measures the derivative at 13 dyadic scales ε=1 through 1/4096 using the [full cell bands](../../round117/species/spectrum.py). The sample covers every component at rest plus .02,.35,1.1,2 along X and (2,−3,6)/7. Counts include multiplicities. The smallest nonzero absolute paired trace separation exceeded 1.65 × 10⁻⁶. Spectral controls near C evaluate the analytic response as a function of λ. The exact endpoint C is attained only in the neutral sector for nonzero short links. The charged formula there is an extrapolation.

For finite biases the same momenta were tested on five modes, namely the smooth neutral wave, the bottom of each counter sector, a neutral +1 W harmonic matching the second charged mode at rest, and the neutral (+2,+2,+2) harmonic. At each absolute field strength the scan contains 1,170 signed cases. Of these the number with a failed stability test was 0, 0, 10 and 22 at |φ|=.001,.1,1,5. Among stable cases 0, 4, 14 and 20 respectively had a sign change in the mode character criterion. This finite list cannot rule out narrow unstable intervals between samples. The signed coefficient is [H(−φ)−H(+φ)]/[2γφH(0)] and the even fractional change is [H(−φ)+H(+φ)]/[2H(0)]−1.

## A proof of small-field instability

The [parallel charged scan](../field/resonance.md) and earlier neutral crossing motivated an analytical test on both sectors. The issue is local to a crossing λ* of D(λ) and −D(C−λ). [proof.py](proof.py) uses rational endpoints and integer interval arithmetic rounded outward at scale 10²⁹. The log bounds use 40 odd terms in (1−b)/(1+b) with a geometric tail. They enclose b, η and C. Opposite endpoint signs bracket a root

    .00030570928 < λ* < .00030570932,
    −.318216 < s = [D′(λ*)−D′(C−λ*)]/2 < −.318215.

Uniqueness near this root follows from the derivative sign. Write the signed four-tick transfer as M=[[U,J],[G,V]] and N=M+M⁻¹. In canonical 2×2 blocks the symplectic inverse has diagonal blocks adj(U), adj(V) and off-diagonal blocks adj(G), adj(J). Hence

    N = [[tr(U) I, Y],[adj(Y), tr(V) I]],    Y = J+adj(G),
    Δ = [(tr(U)−tr(V))/2]² + det(Y).

The second identity follows either by a block determinant or by squaring N−mI. At zero mean Y=0. Write δλ=λ−λ*. At fixed ε>0,

    Δ = s²(δλ−aφ)² + ε²φ² det(Y₁) + Oε((|δλ|+|φ|)³).

Here a is minus the first φ derivative of the half trace difference divided by s. The value is .00016282556 for charged modes, .000000614813 for neutral modes and zero when γ=0. The matrix Y₁ is ∂μY at the crossing. Varying λ alone causes no mixing. The diagonal stiffness changes the trace difference but makes no contribution to Y₁.

For reproducibility, initialize the two vacuum products L,H to identity, with first-order off-diagonal products J,G zero. For each of four ticks with checker value uₙ and mean coefficient gₙ take the vacuum blocks Uₙ,Vₙ and X′ₙ=[[τgₙ/(5uₙ),0],[0,0]]. Update simultaneously

    J ← UₙJ + X′ₙH,    G ← VₙG + X′ₙL,
    L ← UₙL,             H ← VₙH.

Then Y₁=J−adj(G), since closure reverses the final second coordinate pair. Extracting the positive carrier U=U₀ from the denominator permits the sign test without any exponential evaluation. The interval enclosure gives

    −.000042774543 < U² det(Y₁) < −.0000427745420.

The resulting numerical determinant is −5.949266785 × 10⁻⁹. This proves the negative sign independently of floating eigensolvers. Along δλ=aφ the negative quadratic term dominates for sufficiently small nonzero φ at fixed ε. Nonreal z± imply multipliers off the unit circle. The neutral lattice has continuous axial λ through λ* on the infinite line because the function 4K sin²(k/2)+4W sin²(5k/2) increases from zero on (0,π/5). Thus an open interval of accessible neutral modes grows exponentially. Large finite tori can sample this interval. A particular small box need not contain a growing mode. The lowest charged branch starts at approximately .21591826 ε² and can reach the crossing only when sufficiently fine.

Expanding the two roots in δλ/φ gives the leading half-width √(−det Y₁) ε|φ|/|s|. At the center, differentiating arccos(z/2) gives the leading macroscopic growth rate

    √(−det Y₁) |φ| / [1.6 sin θ*] ≈ .00344650853 |φ|.

This is a fixed-ε small-field expansion. The higher-order displacement of the center can exceed the width at small ε. A perturbation diagonal in this same basis, preserving both the vacuum and its first-order mean shape, can move the center but cannot remove the negative determinant. This reasoning places no restriction on a change of the original parity mixing, the crossing or the available momentum set.

[resonance.py](resonance.py) solves the periodic orbit and minimizes the exact discriminant locally, then bisects both edges. On six scales, both signs of .001,.01,.1 and 10⁻⁶, all 48 neutral cases and all 48 zero-coupling controls had accessible unstable modes. For the charged sector 32 of 48 were accessible on the tested lowest branch. At |φ|=.1 the maximum neutral relative errors of leading width and growth predictions were below .021% and .020%. The charged maxima were 1.97% and .732%. The linear charged center lay outside the actual interval in five of twelve cases at this strength. The exact interval was used to choose the finite periodic mode. This is a transfer calculation at that discrete Fourier frequency, without allocating a full lattice of that length.

## Why finite bias leaves a difference

Take φ fixed and λ/ε²→Λ with Λ=κ₀ℓ+(1+κ₀)|p|². Write a=U+cₐμ²+O(μ⁴) and d=V+cᵦμ²+O(μ⁴). The orbit equations give

    (C−25−F′(U)) cₐ + 25 cᵦ = gₐ²/(10U),
    25 cₐ + (C−75−F′(V)) cᵦ = gᵦ²/(10V).

Write uₙ=U,V,−V,−U and cₙ=cₐ,cᵦ,−cᵦ,−cₐ. To leading order bε(sₙ)=bₙ+O(ε²), where bₙ=gₙφ/√(1+gₙ²φ²). The lower vacuum block at λ=0 has first entry xₙ=2+τF′(uₙ). Its checker partner at order one has first entry

    xₙ − τ C [1−2γ bₙ χ],    χ=1 charged, 0 neutral.

The neutral partner filter vanishes at C, while the charged partner carries the full correction. Let the accumulated products L,H,J,G follow the previous recursion with these new diagonal blocks. Also initialize Z=0 and propagate the coefficient of μ² in the low block at fixed λ=0 by

    Z ← Uₙ Z + X′ₙ G + Bₙ L,
    (Bₙ)₁₁ = τ[cₙ/(5uₙ)−gₙ²/(10uₙ²)],     other entries zero.

The signed high-block trace at leading order is −tr H. For 2+tr H nonzero, expand the trace root nearest two. The limit Hfrequency²=αΛ+βφ² follows with

    β = −[tr Z + det(J−adj G)/(2+tr H)]/.64,
    α = 2τ [(xy²−x−y)(1−2γ b₀)+(yx²−x−y)(1−2γ b₁)]/.64,

where x=1+η and y=1+1/η. Corrections to the high diagonal of order ε² affect the isolated low root only at higher order. The common α accounts for the direct stiffness shift. The second term of β contains the different influence of the high partner. It persists even though the high frequency diverges in rescaled units. At φ=0 the coefficient β is the same in both sectors and its contribution to H² vanishes to first order in φ.

For neutral waves χ=0, so β is independent of bias in this limit and is positive, about .000118901091. At p=0 for the smooth neutral field, H²→βφ². Thus taking the zero-momentum limit at fixed bias differs from computing a fractional derivative at zero bias with a nonzero momentum. For charged waves the coefficient uses the shifted high block. The formula assumes a nonzero denominator at the specified φ. It does not assert a stable nonlinear limit for all fields.

[limit.py](limit.py) checked both signs of .001,.1,1,5 on the matched pair and the uniform neutral wave. Maximum relative errors in the limiting squared frequencies at ε=2⁻¹²,2⁻¹⁶,2⁻²⁰ were 5.08 × 10⁻⁷, 1.99 × 10⁻⁹ and 7.75 × 10⁻¹² respectively. These tests use the exact finite periodic transfer and the analytic expansion of the same model.

## Reproduction

Run sh replay.sh with Python 3 and a system LP64 LAPACK. Keep the [R117 species directory](../../round117/species/report.md) beside this round because the scripts import its spectrum and high-precision threshold functions. The replay checks the [initial plan](protocol.md), [resonance follow-up](resonance.md) and [finite-bias follow-up](limit.md), then recomputes all five JSON files. The hashes check local consistency. Numerical libraries can produce different byte-level results. The proof of the discriminant sign uses integer arithmetic and rational enclosures.
