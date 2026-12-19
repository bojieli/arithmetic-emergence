# R1019 · Can a spherical input imitate the quadrupole at the center?

**The complete center trace rejects the spherical explanation on an arbitrarily short ideal onset interval. A single raw phase can accept it.** The distinction needs the neutral component and at least one suitable transverse component, a known isolated solution, and a common sampling parameter. It does not require resolving spatial gradients or measuring the angular mode directly.

The result concerns a scalar incident wave as in [R981](../../round981/isotropic/report.md). I also test an ideal scalar change of playback time below. Neither definition includes arbitrary internal forces or changes of preparation.

## A causal compatibility test

Use speed-one coordinates in three physical dimensions. Let F include the vacuum 1, let M be the symmetric graph Laplacian divided by eight, and use pointwise products. Assume a smooth known radial solution on the finite domain of dependence, with separated incident data, and set

    G(F) = ½ F M(F²),     HZ = DG(F)Z = ½ Z M(F²) + F M(FZ).
    NZ = mean over graph channels,     QZ = Z − 1 NZ.

A neutral incident monopole of free center history g, zero before a, has regular free solution B = 1 ∫[t−r,t+r] g(s)ds/(2r). Its linear response Rg at the center in the body obeys

    Rg(t) = 1 g(t) + ∫[a,t] K(t,s)g(s)ds,
    K(t,t) = −½ ∫[0,t] H(t−r,r)1 dr.

Indeed, for Z solving the linearized equation, scattered data zero at launch, the center correction is −∫[0,t] r H(t−r,r)Z(t−r,r)dr. Substituting B gives the displayed diagonal since the lower limit on r is (t−s)/2. Every additional scattering integrates over a causal triangle with characteristic width at most t−s. More explicitly r times the radial retarded operator integrates σ times its source with weight ½ over 0≤u≤t, |r−t+u|≤σ≤r+t−u. For an impulse at s the free weighted kernel is bounded by ½ and supported on u+σ≥s. Iteration gives a factor at most C^n(t+r−s)^n/n! by ordering u+σ and bounding the other coordinate by the fixed horizon. Thus K is bounded and all later terms vanish on the diagonal.

The neutral part NR is a second-kind Volterra operator with identity diagonal. Its inverse is causal by the same iterated-integral estimate. Every candidate scalar center record z must pass

    Qz = QR (NR)⁻¹ Nz.
    sup |Qz| ≤ C δ sup |Nz|   on [a,a+δ] for δ small.

The second inequality alone suffices here. It is also a consistency test if the scalar waveform is unknown. In a perturbation expansion, the order-one trace fixes the entire order-one monopole. Subtract its predicted quadratic response before applying this test to order two. This subtraction matters for the comparison of [R976](../../round976/stationary/report.md) and R981.

## What the missing angular mode contributes

Take only the ℓ=2 Legendre coefficient of a plane pulse, as in the R976 truncation. Write its scalar generating function f(a+x)=C x^k+O(x^(k+1)) for x positive, zero before a, with integer k≥1 and C nonzero. R976 uses a=155, k=3, C=−6/70³. The incident coefficient is

    b(t,r) = (5/2) ∫[−1,1] P₂(μ) f(t+rμ)dμ.

Only the finite past cone is needed, so the launch can be cut off farther out. Write U for the linearized ℓ=2 coefficient with free part 1 b. At first order regularity kills it at the center in every graph channel. At second order only the spherical average contributes at the center. Its field Y has zero initial data and solves

    (□+H)Y = −S,      S = [½ F M(U²) + U M(FU)]/5.

This is also the difference of the ℓ=0+2 and ℓ=0 quadratic center predictions, since the angular cross term vanishes. The sign of the incoming quadrupole cannot be recovered this way.

**Front asymptotic.** As δ decreases to zero,

    Y(a+δ,0) = −5 C² M F(a,0) δ^(2k+2) log(1/δ) / [4(k+1)²] + O(δ^(2k+2)).

The fixed scale inside the logarithm can be changed by the remainder. To verify the coefficient, restrict to the strip a≤t+r≤a+δ, t≥0. The retarded propagator in degree two has the same triangle bound as the radial one since angular averaging inserts a Legendre factor of modulus at most one. The incident coefficient satisfies |rb|≤C₁δ^(k+1), |b|≤C₁δ^k. Integrating the potential term in the strip gives at most C₂δ sup|rU| in weighted norm, absorbable on the left. Hence r(U−1 b)=O(δ^(k+2)). The radial integration interval also has length at most 2r, giving U=O(δ^k) even at small r. Thus

    |rS| ≤ C₃ δ^(2k+2)/max(r,δ).
    sup |rY| ≤ C₄ δ^(2k+3) [1+log(1/δ)].

The latter follows by integrating the source in (u+σ,σ) and absorbing the H term as before. At the center the integral of rHY is therefore lower order. The integral of rS is evaluated along t+r=a+δ exactly. For r≥δ,

    b = 5 C δ^(k+1) [1+O(δ/r)+O(δ)] / [2(k+1)r].

This follows by changing variable to x=t+rμ−a and using P₂(1)=1. Substitution leaves b² MF/5 at leading order because M1=0. Replacing F by F(a,0) costs O(r+δ) inside the coefficient. All errors and the r<δ segment integrate to O(δ^(2k+2)). The remaining dr/r integral gives the claimed logarithm.

For MF(a,0)≠0 this violates scalar compatibility. The log term is entirely transverse, whereas the neutral part is at most O(δ^(2k+2)). Even one fixed transverse projection with nonzero overlap with MF(a,0), together with the mean, suffices. More generally a causal differentiable scalar-age detector must reproduce the desired scalar functional on the range of R, and annihilate these Y records if their true incident scalar age is zero. The two requirements are compatible on the scalar range plus a single known Y direction by the separation above. The proof extends to any finite set of axisymmetric degrees ℓ>0 with that same generating waveform. Each leading coefficient replaces the factor 5 by 2ℓ+1 because Pℓ(1)=1 and the mean of Pℓ² is 1/(2ℓ+1). The coefficients add with one sign. This cannot simply be summed over the actual infinite plane decomposition since the remainder is not uniform in ℓ. This gives no general inverse for arbitrary angular mixtures.

## Actual opposed plane pair

There is also a direct test for the infinite angular sum. For the incident field [f(t+z)+f(t−z)]/2 in a fixed spatial axis z, let Ypair be its spherical second-order term. Let Ymono denote the same coefficient for the matched monopole. Then

    (Ypair−Ymono)(a+δ,0)
      = − C² δ^(2k+1) D / [4(2k+1)] + O(δ^(2k+2) log(1/δ)),
    D = ∫[0,a] M F(a−r,r) dr.

In particular, the R938 opposed pair has power seven at onset, in contrast with power eight times a logarithm for a single quadrupole. This calculation is continuum and perturbative. On its own it does not estimate the size of the later measured gain.

To see this, split the linearized response into two plane contributions. The component from t+z has support in t+z≥a by finite speed. At a point of the strip t+r≤a+δ, the past sphere of propagation time b intersects this support in a fraction at most min(1,δ/(2b)). The retarded wave kernel multiplies the spherical mean by b, so the potential operator acting on such a component has sup norm O(δ) on the strip. The free component is O(δ^k), hence the scattered part is O(δ^(k+1)) on the same support. The t−z estimate is identical.

On the center past cone t+r=a+δ, r≥δ, the two incident caps are disjoint up to measure zero. The spherical mean of the squared scalar incident field is exactly

    ∫[0,δ] f(a+x)² dx / (4r).

Products involving scattering cost an extra O(δ) in the source bound since each component is confined to a cap of fractional area at most δ/(2r). Hence the leading averaged source is the displayed mean times MF. In the entire strip r times the averaged source is O(δ^(2k+1)), giving rYpair=O(δ^(2k+2)) by the triangle estimate. Thus the center H term and r<δ segment are lower order. Integrate the leading source along the cone and shift F and the upper endpoint to their δ=0 values. Finally Ymono is O(δ^(2k+2) log(1/δ)) by the single-degree calculation with ℓ=0. This proves the difference formula without truncating the plane. The ray vector D is transverse, so D≠0 suffices for scalar rejection, and D outside the span of 1 and F_t suffices for the joint case below.

## Phase and playback

For projected launch phase θ, let L(t)=Dθ at the isolated center. This is the imaginary part of the ratio of the perturbed and unperturbed launch projections on Fourier index two of the last five coordinates. It kills 1. Consequently L Rg is a first-kind Volterra integral with diagonal d(t)=L(t)K(t,t). On any onset interval where |d| is bounded below and the projected kernel has bounded time derivative, differentiation reduces the phase equation to a second-kind equation. Every continuously differentiable phase change that starts at zero can be reproduced there by a continuous scalar g. This is a causal but noise-sensitive inverse. It can fail across diagonal zeros, and does not imply equality in the corrected R941 readout. The phase from a shared first-order monopole has the same readout curvature in both hypotheses, so the phase difference at order two is just L Y.

A scalar playback warp F(t+ε²w(t),0) instead requires Y=w F_t at every instant. The onset already excludes it when MF(a,0) and F_t(a,0) are linearly independent. A monotone single phase admits local playback by inversion. **Joint scalar and unknown playback.** In fact the ideal obstruction survives a smooth unknown reparameterization close to the isolated orbit. Let V=F_t(t,0) and suppose 1 and V are independent at onset. Write A(t)=[1,V(t)], B(t)=(AᵀA)⁻¹Aᵀ. If z=Rg+wV, then Bz is a two-output second-kind Volterra equation for (g,w), with identity instantaneous coefficient and the integral acting only on g. Its inverse is bounded locally. Therefore

    sup |(I−AB)z| ≤ C δ sup |Bz|.

The leading term of Y violates this inequality whenever MF(a,0) is outside the span of 1 and V(a). Equivalently MF and QV must be independent. Even a first-order playback ambiguity is removed in this local model since the two-output equation first fixes both lower-order functions and hence their common second-order cross terms, given enough differentiability. A detector could use three fixed linear combinations with independent responses to 1, V(a), MF(a,0). This is a perturbative comparison of curves near a common isolated history with a fixed launch reference. It does not establish self-calibration from an arbitrary unknown trajectory.

## Numerical checks

[Replay](replay.sh) with `sh round1019/center/replay.sh mixed weak pure` from project root. Outputs (`results.txt`) use the R858 folded solver and R976 wave code, recomputing the pure degree-two difference through T=219. Coarse center fields and differences match the saved predictions within 4×10⁻¹³. [mono.cpp](mono.cpp) integrates the scattered linear variation for each hat function of a continuous piecewise-linear incident waveform, adding its exact free part in [rank.py](rank.py). There is no overlap before time 8. The first knot is fixed to zero at 155. Give the alternative one freely chosen scalar value at every subsequent sampled time, spacing four, and compare all 125 channels. Table entries are relative Euclidean errors on those channels, with a separate unrestricted fit at each horizon. The warp uses centered unit-time differences of F. The final columns use the 219 horizon.

| Clock | Best scalar through 187 | Best scalar through 219 | Scalar matching mean | Scalar matching phase | Best playback warp |
|---|---:|---:|---:|---:|---:|
| W | .9855 | .9494 | .9770 | 2.7814 | .7425 |
| M | .9095 | .6720 | .8663 | 1.3527 | .4188 |
| P | .9017 | .6576 | .8565 | 1.2835 | .4388 |

On h=.5, dt=.04 the 16-column scalar matrix has rank 16 and condition number 1.11–1.59. Appending Y increases its rank by one. Fitting only phase or only mean achieves relative errors below 10⁻¹³ in the fitted channel. The phase matrices have condition numbers 389–411 versus ≤1.05 for the mean. The phase-matching scalar integrals through 219 are .1062, .1575, .1545 in units of the quadratic coefficient, despite the pure quadrupole having zero incident monopole. The onset phase diagonals are .410, .428, .436, and norms of MF are .0571, .1397, .1702. The corresponding absolute cosines with sampled velocity are below .044. Projecting out velocity independently at every sample and refitting all scalar controls leaves .7328, .3308 and .3500 of the original norm. These are joint-fit residuals. For M the denser cadence gives .3506. The onset QV norms are .1296, .3158, .3309, and the MF cosines with QV are −.0298, .0435, .0114.

For the full opposed pair, the D norms from a trapezoidal characteristic integral with linear interpolation in radius are .1537, .4495, .5184. Their cosines with QV are −.9140, −.8255, −.7570. Changing to the coarse grid shifts each norm or cosine by less than .0003. These support the nondegeneracy hypotheses for the actual pair. They are numerical checks of the required isolated-state quantities, not certified errors or a numerical measurement of the small-power onset itself.

The coarse h=1, dt=.0625 best scalar residuals at 219 change by less than .0006. Halving knot and sample spacing for M gives .6785 and phase condition number 2209. The finite-difference transfer has prefront leakage, up to 2.45×10⁻⁵ for a unit hat at spacing four on the finer grid. The fits are batch diagnostics, not exact causal inversions. At ε=.0031655 the mixed best scalar residual through 219 is only 1.45×10⁻⁸ RMS per field entry. Observing the arbitrarily early δ⁸ log term is harder still. The continuum proof uses exact traces and known preparation. The sampled test cannot exclude unmeasured high-frequency scalar controls, unknown initial field changes or other incident modes. It establishes no universal clock calibration or permanent age gain.
