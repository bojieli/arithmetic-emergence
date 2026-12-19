# R609 • Equilibria and radiating instabilities at fixed spectrum

**The linear spectrum alone fails to predict the clock, its preparation shift, or its leading decay channel.** A real symmetric circulant rearrangement within the same charge-resolved eigenvalue lists closes one radiation channel of the radial core. A different bound sideband then couples to the neutral continuum. The effect is also present for the original dynamics. These mechanisms require mode overlaps and the assignment of eigenvectors to nonlinear products. They establish no uniqueness theorem for the original group.

## What changed

The R600 operator C acts in C order ((x·5+y)·5+z) on 125 sites. The radial equation is Ẍ = ΔX − X·C(X²)/2 with pointwise products and vacuum X=1. C already includes the factor 1/8. No extra 1/125 belongs in the force. The original and R600 models have identical linear eigenvalue multisets per central wavenumber and the same neutral Laplacian. R600 is Abelian and its x-independent field subspace is invariant. In this subspace nonzero z Fourier modes evolve locally in y except for their coupling via z-neutral products. Thus independent integer translations z→z+s(y) are exact symmetries there.

For the original R600 assignment, charged squared masses for z wavenumbers ±2 and ±1 in that subspace are μ=.1727457514 and b=.1291940014. The neutral y Laplacian D has nearest-neighbor weights 1/8. A harmonic n has z wavenumber 2n modulo 5. In the weak-amplitude reduction the orientation is specified by intensities p_y≥0 with sum 1. Elimination of the massive static and second harmonics gives the following quartic coefficient in the R482 convention. The zero eigenvector of D is excluded from its pseudoinverse.

    K = [D − (D+2μI) D⁺ (D+2μI)]/2
    L = b/4 − (b/2+μ)²/(b−4μ)
    λ = (5/4) pᵀ(K+LI)p

The two nonconstant eigenvalue pairs of K+LI are −.558413 and −.344887. Uniform intensity maximizes λ at .0331426, and concentration on one y site minimizes it at −.418507. Phases remain undetermined at this order. This orientation test misses the counter-rotating and combination modes. See weak.py, weak.txt.

For the second Abelian assignment, in charged blocks c=±1, exchange the eigenvalues at x momenta a=0 and a=c for every y momentum. The mirrored exchange preserves reality. The x-uniform mass in this block becomes .62228279 in place of .3594357. The lighter eigenvalues are still available to x-dependent perturbations. Cswap.npy is the resulting matrix. The assertions inherited from R600 check the neutral sector and eigenvalues. This matrix is a designed control with signed off-diagonal entries. It does not establish an equivalent local positive-weight graph.

## Rest clocks and preparation

Use the R494 reference carrier at ω=.394591845 for strong mixed and pure, and .407 for weak mixed. For each reference compute the harmonic action Q=ω∫r²Σ n²|X_n|²dr, summed over signed n and y, averaged over x. Match this scalar and solve the stationary equations in three reflection-even y representatives using weights 1,2,2. The terms mixed, pure and weak label the reference and its Q. In the uniform comparator both strong solutions have the same internal orientation and slightly different Q. The comparator coordinates differ from those obtained by applying the R602 linear transformation to the initial data.

|Reference|Q|Mapped launch ppm|Uniform ppm|One y site ppm|Swapped uniform ppm|
|---|---:|---:|---:|---:|---:|
|Mixed|17.713495|−5711.90|−1809.72|−52774.91|+2026.42|
|Pure|17.785395|−5278.72|−2196.26|−53889.23|+1685.39|
|Weak|10.759013|−1085.13|−424.88|−5688.31|+317.08|

The mapped column uses the direct radial frequency relative to the native evolution over t=200…950. R602 was visible at registration, and the replication differs by less than .89 ppm. Other columns use N=4, h=.5, R=500 static frequencies relative to ω. The direct radial estimates in pre611.txt were frozen before the R611 comparison. Their maximum differences from R611 were .256 ppm for uniform, .674 ppm for weak concentrated and 56.1 ppm for strong concentrated. For the original R600, direct 125-field nonlinear harmonics agree with the reduced forces to 7×10⁻¹⁷. The maximum unpinned N=4 residual of the mixed uniform profile is 7.04×10⁻¹⁴ with omitted-force norm 2.85×10⁻⁶, falling to 7.04×10⁻⁸ at N=5. The strong concentrated profile has 2.01×10⁻⁸ residual and .00245 omitted norm at N=4. Its N=5 frequency changes by 1.05 ppm relative to the reference and its omitted norm falls to .000446. See equilibrium.txt, residual.txt, scores.txt, compare.txt, shifted.txt.

The files {mixed,pure,weak}_{uniform,solo,swap}.npz have R494 conventions. A is the deviation and B its radial derivative at r=.02i from 0 to 400. The 13 x,y representatives obey simultaneous inversion. Re and Im columns encode each positive n with its negative included by conjugation. Harmonics n≥2 taper from r=200 to 280. The corresponding .bin files have layout [4,125,1601] in float64 at r=.25i. Entries 0 and 1 are X−1 and P. The remaining two entries are unused zeros. prepare.py gives the reconstruction formula.

## Perturbations along y

For the original Abelian uniform solution, vary charged amplitude and velocity by a fraction ε cos(2πqy/5). Higher products with harmonic divisible by five permit intersite action exchange. Before this matters, δQ≈2εQ on a given site. Compute Q′ by static linear response in the same y mode, using the neutral eigenvalue (1−cos(2πq/5))/4 for the variation and zero for the background. The relative phase rate per ε is then 2Q/Q′. The tangent norm slope follows by multiplying by the time tangent norm and dividing by ω.

|Reference|q|Norm slope predicted|Observed 5k…30k|Phase projection slope predicted|Observed|
|---|---:|---:|---:|---:|---:|
|Mixed|1|.006951|.006941|−.008153|−.008144|
|Mixed|2|.004425|.004415|−.005190|−.005184|
|Weak|1|.000895|.000881|−.0008445|−.0008445|
|Weak|2|.000559|.000538|−.0005275|−.0005274|

The nonlinear ±.01 q=1 tests give phase rates per ε of −.00233234 mixed and −.000385866 weak versus −.00233451 and −.000385802. By t=150k the mixed phase difference in this Fourier component reaches ±3.498 radians while the three representative amplitudes retain a coefficient of variation under .009. Thus a large tangent can measure dephasing with little loss of localization. See shear.txt, tangentfit.txt, extended.txt.

The phase stiffness estimated by eliminating nonphase directions from the static Hessian is small and sensitive to the q=0 residual. Subtracting that defect, the ratio −κ/Q′ predicts slow growth near 4.69×10⁻⁸ and 6.25×10⁻⁸ in the two mixed modes, consistent across N=5…8, h=.5 and .25. The original radial instability develops too early for a clean direct validation. For the swapped mixed core the signed pencil gives growth 1.976×10⁻⁷ at q=1 and oscillation 1.692×10⁻⁷ at q=2. Fitting scaled sinh or sin with a free offset through 1M gives 1.954×10⁻⁷ and 1.572×10⁻⁷. Fits drift substantially by 1.5…2M. Late tangent overflow is excluded from any rate claim. See refined.txt, swappedphase.txt, signed.txt, shiftfit.txt, ultrafit.txt.

The concentrated strong branch fails much earlier despite dQ/dω<0. A qx=0 random tangent grows at .00552 over 400…1000. Its high-frequency component gives .00543 near .785 and .00638 near .793 for 400…1000 and 500…1100, with similar results at half step or half spacing. The outgoing N=7 pole gives .00607 near .79710. The nearby-mode identification is less precise in this short nonlinear transient. Mixed E100 falls to 10.36 by 30k. Weak concentrated E100 remains above 11.0969, and the sampled time-projected random tangent norms remain below 1.5 times their starts across qx=0,1,2 at 30k. See poles.txt, complexpole.txt, multiple.txt, checkfit.txt and tangentfit.txt.

## Radiation-induced growth

Use a Floquet perturbation with radial coefficients u_j=rδX_j, time dependence exp[(γ+iΩ−ijω)t] and z factor exp(4πijz/5). In one signed representation let f_j=jω−Ω. The bulk pencil has diagonal time term (γ−if_j)² and the Hessian of the interaction. Multiplying by u†, summing over radial points and harmonics and taking the imaginary part leaves

    S = Σ f_j ∫ |u_j|²dr
    F = Σ Im[u_j* ∂r u_j] at R
    2γ S = −F.

Use the same quadrature and degeneracy weights as in the Hessian. The outward branch has radial momentum with the sign of f_j, or positive imaginary momentum in a closed channel. The sign of F is the sign of a wave action flux, whereas physical radiated power is positive. A bound mode with negative S grows if its positive-frequency radiation dominates. The opposite signs work as well. The balance identity is a consistency check on the pole. The nonlinear evolutions supply independent tests. Background radiation and truncated outgoing boundary conditions limit this frozen-profile analysis.

**R600 uniform.** The initial dilation probe found the excited .7994 line but missed the stronger .7861 line. After seeing the dominant FFT frequency, replacing the probe by the fundamental located that second pole. In each case j=1 has f₁<0, and j=3 radiates with f₃>√b. In the mixed case the j=3 flux supplies essentially the entire net flux. Direct complex center readout in 10k Hann windows over 50k…300k gives the following rates in units of 10⁻⁶.

|Reference and discretization|Lower predicted|Lower observed|Upper predicted|Upper observed|
|---|---:|---:|---:|---:|
|Mixed h1 dt .1 R200|13.721|13.804|13.061|13.158|
|Mixed h1 dt .1 R400|13.721|13.824|13.061|13.146|
|Mixed h.5 dt .05 R200|13.750|13.786|13.092|13.143|
|Pure h1 dt .1 R200|14.246|14.318|13.508|13.568|
|Weak h1 dt .1 R200|.0311|.0315|.0454|unresolved|

For mixed h1 dt .1 the offsets are .78613748 and .79947211, against .78613724 and .79947211. The weak lower amplitude changes by less than 1%, and its carrier drifts, so the weak rate is provisional. First 1% E100 loss occurs at 509700 for dt .1 and 615700 at .05, close to the delay ln(4)/γ expected for a numerical seed proportional to dt². An explicit charged conjugate seed ±.001 moves it to 341050 or 337850 at .05, versus 446800 for +.00025. The onset depends strongly on preparation. See resolved.txt, fluxground.txt, flux.txt, ultrafit.txt and seedfit.txt.

## Native control

At N=5 and h=.5, the inversion-even R494 pencil predicts mixed Ω=.78758508, γ=5.988×10⁻⁶ and Ω=.78865647, γ=2.522×10⁻⁶. The pure counterpart has Ω=.78553968 and γ=9.364×10⁻⁶. In the first mixed mode j=3 contributes 102.0% of the net wave action flux, with a small negative j=0 contribution. The same mechanism is predicted on the R594 modified branch. Weak native growth is estimated at 1.05×10⁻⁸ and 5.27×10⁻⁹ without long-time verification.

The first direct 125-field runs at R=240 failed a boundary check. Their damping started at r=40, where about 2.7% of the squared charged profile norm remained outside. The predicted spurious attenuation was of order 1.4×10⁻⁶ per unit time. Both cores decayed rapidly. The usable R=320 runs put the same absorber at r=120, with estimated profile overlap below 4×10⁻¹⁴ per unit time. Mixed runs evolve all 125 fields. Pure validation additionally imposes exact y-independence using 25 x,z fields, excluding the known faster y-breaking instability. A reduced pure loader trial with incorrect stride was discarded. The corrected code reads five consecutive z sites per x and skips the other 20. A launch perturbation multiplies the charged displacement by 1+ε and velocity by 1−ε. Measured sidebands use center projection onto the conjugate fundamental in 20k Hann windows. Rates below are in 10⁻⁶ with h=1, ε=.001.

|Reference|dt|j|Ω predicted|Ω observed|γ predicted|γ observed|
|---|---:|---:|---:|---:|---:|---:|
|Mixed|.1|1|.78765218|.78765373|5.800|5.952|
|Mixed|.1|1|.78871949|.78872048|2.437|2.466|
|Mixed|.05|1|.78761801|.78761957|5.812|5.960|
|Mixed|.05|1|.78868719|.78868819|2.434|2.490|
|Pure|.1|1|.78562355|.78562559|9.586|9.576|
|Pure|.05|1|.78558215|.78558350|9.405|9.382|
|Mixed|.1|2|.44868992|.44868945|2.025|1.991|
|Mixed|.05|2|.44867185|.44867126|2.006|1.956|
|Pure|.1|2|.45027139|.45026947|24.494|24.456|
|Pure|.05|2|.45023375|.45023161|35.159|35.065|

The primary mixed j=1 interval is 50k…300k. At zero explicit seed its rates are 5.953 and 2.465 for dt=.1, and 5.960 and 2.487 for dt=.05. The primary mode starts about four times smaller at the finer step, consistent with a second-order numerical seed. For pure, the primary narrow scan of 50k…300k gives 9.983 at dt=.1 but fails at dt=.05 due to late carrier drift out of the window. Widening the search recovers 9.240 there. The table uses 10k…150k for pure to focus on the linear regime. The j=2 search was motivated by the late drift and the swapped branch. Its mixed fit uses 50k…210k. This mode can be read through the j=1 satellite near ω−Ω≈−.0556. In pure it grows to 2.85% of the carrier in that projection by 290k at dt=.05. Its positive action is balanced by negative signed j=0 outgoing flux. The pure configuration is vulnerable to this channel even within y symmetry. See native.txt, nativeflux.txt, nativedisc.txt, nativefit.txt, nativewide.txt, nativeextra.txt, otherdisc.txt, otherflux.txt and extrafft.txt.

## Swapping the charge assignment

Raising the accessible j=3 mass in the x-uniform sector makes 3ω−Ω≈.39705 fall below .62228. The .789126 pole's computed growth drops to roughly 10⁻¹⁷ in the N=5 truncation. Extremely small residual rates are sensitive to other outgoing harmonics and precision. A ±2 charged conjugate seed of .001 and a zero-seed run each lose at most 7.4 ppm E100 through 1.5M. Other x modes were probed with random tangents over 75k. The qx=1 and 2 norms peak at 49.39 and 50.61 from 37.96. The qx=0 time-projected norm grows from 36.85 to 180.79, with secular dephasing along y. See swap.txt and shiftfit.txt.

The signed-frequency scan then found two other growing modes. The signed convention uses spatial exp[2πi(qx·x+qy·y+2jz)/5] and time exp[(γ+iΩ−ijω)t]. The conjugate spatial projection with a positive exponential reads time frequency jω−Ω for a real field. A simultaneous shift by five in all j and 5ω in Ω produces a Floquet alias. In particular Ω=1.767862 and .209095 are related by conjugation and reindexing. Treating these as separate modes at low N would overcount them.

* At qx=qy=0, j=2 binds near .58169 and radiates through the massless neutral channel. The N=5 result is Ω=.20909514, γ=2.82076×10⁻⁶. The signed action is positive, and j=0 supplies 99.998% of the negative signed flux. The analogous weak rate is 1.43×10⁻⁸.
* At qx=1, qy=0, j=−2 binds near −.33702. The shifted light eigenvalue is accessible in this sector. The neutral channel has mass √μ, below |Ω|≈.45377. The N=5 rate is 2.60747×10⁻⁶. A nearby damped j=1 dominated mode has Ω≈−.45343 and γ≈−.000325. The separation decreases as the step increases. At dt=.001, .05, .1, .125, .15, .175 the growing pole gives 2.606, 2.951, 4.183, 4.960, 4.904, 3.492 in 10⁻⁶ units. The frequency difference changes sign near .14 and the growth peaks nearby. This accounts for substantial time-step sensitivity. Changing h or outer radius alters the tested rates by less than .2%.

R636 independently measures the qx=1 growth at dt=.025 and .1 as 2.700 and 4.190 ×10⁻⁶, versus the predicted 2.688 and 4.183. See signed.txt, signflux.txt, stepbias.txt, partner.txt. The scan targets a finite set of probes near thresholds. It cannot exclude additional growing modes.

## Launch projections and loss timing

The discrete calculation first solves for the stationary background at the same action using the finite-step carrier symbol and fourth-order spatial operator. For a complex symmetric signed pencil and its right mode x, the coefficient of the excited pole can be estimated from the residue using the bilinear pairing

    d_j = sinh[(γ+iΩ−ijω) dt]/dt
    c ≈ Σ x_jᵀ(δP_j+d_j δX_j) / (2 Σ x_jᵀ d_j x_j).

The data δX,δP are the sampled R494-format launch minus the discrete stationary solution with its centered velocity, plus any explicit seed. Repeated harmonics with the same central wavenumber use the same initial spatial projection. The pole is normalized by its near-center bound harmonic. This approximation neglects the derivative of the outgoing boundary relation and uses the staggered radial grid. The earlier polelaunch.py used a second-order outer correction inconsistent with the fourth-order bulk. The corrected launch4.py applies the fourth-order outer stencil and matching dispersion. Use launch4.txt for predictions.

R632 and R633 rates had been communicated during this calculation. The absolute launch projections were computed before inspecting their demodulated amplitudes. R632 tests the opposite x sign, so its second component is excluded. Extrapolating log amplitude back from 50k…250k gives the following comparison at dt=.05. These are absolute near-center coefficients.

|qx|Random seed scale|Predicted|Observed|Predicted γ ×10⁶|Observed γ ×10⁶|
|---:|---:|---:|---:|---:|---:|
|0|0|4.041×10⁻⁷|3.923×10⁻⁷|2.808|2.810|
|0|10⁻⁷|4.099×10⁻⁷|3.980×10⁻⁷|2.808|2.810|
|0|10⁻⁵|1.032×10⁻⁶|1.017×10⁻⁶|2.808|2.817|
|1|10⁻⁷|3.867×10⁻⁹|3.855×10⁻⁹|2.951|2.952|
|1|10⁻⁵|3.867×10⁻⁷|3.857×10⁻⁷|2.951|2.967|

Thus even a nominally unperturbed start projects onto the growing mode. The qx=1 projection scales with the random seed as required by symmetry. In the independent five-site radial test, directly perturbing j=2 with amplitude .001 gives the predicted center ratio .001515 versus .001513 from t10k…250k at dt=.1. The unseeded ratios are 3.779×10⁻⁵ and 3.700×10⁻⁵. Over 100k…1100k the measured seeded rates are 2.830×10⁻⁶ and 2.813×10⁻⁶ for .1 and .05. See lines.txt, secfit.txt.

With the R609 normalization including 4π, the outgoing power through r=100 is estimated by

    P(t)=8π Σ_j (−Im d_j) Im[x_j* ∂r x_j] |c|² exp(2γt).

For distinct x momenta add the powers and integrate in time. The result for E100 loss thresholds was frozen in power.txt before inspecting the R631 crossings. The CPU .001 dt=.1 case is retrospective and gives first 1% loss at 1.7256M versus 1.7262M estimated. A longer unseeded dt=.1 radial trace gives 3.1093M and 3.5148M for 1% and 10%, versus 3.0407M and 3.4508M. For the R631 full 125-field dt=.1 random 10⁻⁵ case, predicted 0.01%, 0.1%, 1%, 10% times are 1.748M, 2.032M, 2.311M, 2.588M. Actual times for the first three are 1.747M, 2.030M, 2.395M and the system has lost only 3.29% by 3.446M. The linear extrapolation fails at larger amplitudes. The R631 dt=.05 10⁻⁵ case reaches 0.01% loss at 2.329M versus 2.328M. The R609 unseeded dt=.05 radial run reaches 1% loss at 3.668M versus 3.565M. The R631 forecasts and current matches are in thresholds.txt.

## Reproduction and scope

Run bash replay.sh from this folder for analysis with the stored traces. Set STATIC=1 to rebuild the equilibrium, pole and projection tables. EVOLVE=1 additionally invokes CPU jobs on cloudml3 using R501 initial files. Several scripts adapt previous round solvers by text substitution. They depend on the corresponding versions in this workspace. protocol.md and stability.md record the original plan and subsequent targeted tests. An earlier trial reading the wrong pure stride, and R240 runs with overlap between absorber and core, are excluded from the validated comparisons. Some late y tangent squared norms overflow once the radial background changes, so phase-rate fits are restricted to the early interval.

These are spherically symmetric spatial calculations. The full 125-field runs allow internal x,y motion, which is distinct from allowing nonspherical position dependence. The harmonic solutions are approximations with radiative tails. Finite-time persistence and closing a single open channel give no evidence of exact particle number, exact periodic localization, or asymptotic stability.
