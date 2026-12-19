# Does an arithmetic launch generate its own neutral field?

**Yes at nine counter states, with an important limitation on refinement.** The R119 arithmetic launch produces a positive spatially averaged source and measurable reciprocal feedback without a drive. A separate rotating charged mode produces a finite normalized mean with finite perturbation energy density on macroscopic scales. Its frequency diverges as the spacing shrinks. In the [25-state follow-up](p25/report.md), two charged modes have finite frequencies as well as a finite response.

## Equations and sign

Adopt the [R119 affine increment](../../round119/affine/protocol.md) inside unit displacement and the [R118 interaction](../../round118/finite/report.md). At a checkerboard sample ±U, apply the on-site increment (−.8+.2 log |U|)d exactly. No higher-order logarithmic increment is included. Both initial slices and every update are checked against |d| ≤ 1. The largest displacement across all nine-state tests was .213780. The time step is .2 before multiplying time and distance by ε. K = K₀ε² and H = 1+K₀−K with K₀ = .20890894205. L includes the actual fifth powers, in particular the shift of z by ±5x on a fifth y move.

Write P for averaging z, Q = I−P, T = I−L/C, C = 12(1+K₀), J = Q+TP, v = Jd and S = TPd. With b(S)=S/√(ε²+S²) and M_i = ½ Σ_j c_ij (v_i−v_j)², varying −γ Σ b(S)M gives

    γ { TP [ b′(S) M ] + J B },
    B_i = Σ_j c_ij [ b(S_i)+b(S_j) ] (v_i−v_j).

The checker itself has Jσ = 0. Hence this calculation on deviations includes the full interaction. The sum of B vanishes by antisymmetry. The spatial mean added acceleration is γ mean(b′ M). It is nonnegative at γ = .001. Individual sites may differ in sign. If e is the positive temporal ground vector normalized to unit mean and X is the spatially averaged deviation, then

    W_n = e_(n−1) X_n − e_n X_(n−1),
    (W_(n+1) − W_n)/.04 = γ e_n mean(b′ M).

All initial means vanish here. The peak instantaneous residual of the summed acceleration identity is below 4 × 10⁻¹⁶. This identity does not equate source strength with total energy.

## Arithmetic experiment

The visible periods are 18, 40 and 80. The counter period is nine. Both initial slices have the same checker peak on a given parity. The preceding deviation is zero. Use the current [R119 launch](../../round119/affine/sim.cpp) with a = 2, b = 4, gap 10 and amplitude .1. A is a counter impulse minus its mean on x = 2 modulo nine and y = 8, with W harmonic four. B is a real counter harmonic four on y = 18 with W harmonic five. There are no writes afterward.

At ε = 1/8 after eight ticks the measured W impulse divided by .04 is .000107628884. The normalized mean, the average of the last two slices divided by ε e₀, is .000150744168. Its spatial standard deviation is .000498503, so a single aperture cannot be replaced by the global mean. Reversing the launch leaves the measured mean unchanged. Halving the input gives .0000376860, nearly a quarter. The full A impulse retaining its neutral component gives .000150794 and a much larger spatial variation .00483838.

Project the terminal state onto the B counter and W harmonics, averaged over the entire graph with cosine normalization. Half the sum of the two projections at ±.001 minus the zero-coupling projection has magnitude 1.366 × 10⁻⁹. This is the reciprocal charged response. Halving both inputs gives 1.707 × 10⁻¹⁰, close to one eighth. Reversing both inputs reverses the complex response with unchanged magnitude. This is a finite contact test, without separated bodies or a measurement of radial attraction.

At tick two the spatially averaged Fourier bins 1 and 9 have magnitudes 9.28 × 10⁻¹¹ and 6.57 × 10⁻¹¹ in this normalization. The doubled index 2(9 arg Z₁ − arg Z₉)·9/(2π) equals 2 modulo nine within 3 × 10⁻⁸ at the anchor. Multiplying by 160⁻¹ modulo nine gives 8, as expected for 2 × 4. This uses an unfiltered lattice mean, so the absolute threshold of the summed detector does not transfer. It is one consistency check, not a new accuracy survey.

At ε = 1/32 with the same .1 input the normalized mean after eight ticks is .00241188. With input .1ε it is .00000235556. Fixed ticks, physical duration and finite energy cannot all be inferred from this short test.

## Why nine states give a fast charged sector

For a counter harmonic r the fifth x and y strides commute up to the phase exp(±2πi·25r/9). On any unit vector ψ in a nonzero harmonic, with A and B these unitary strides,

    2 sin(π/9) ≤ ‖(AB−BA)ψ‖ ≤ 2(‖(A−I)ψ‖ + ‖(B−I)ψ‖).

Therefore every charged eigenvalue of L is at least H sin²(π/9)/2. It cannot scale as ε². The upper band edge is also separated by checker conjugacy. Taking a small projected eigenvalue by silently ignoring the fifth y shift would change this conclusion. The unit-amplitude normalization of a slow charged field in R118 is unsuitable here.

Test instead a rotating real harmonic r = 4 or 1 in the lowest x profile with zero visible y and W momentum. The deviations are independent of parity because the affine slope is identical on both sublattices. This invariant reduction uses x and z modulo nine. The displacement amplitude is h ε², h = 1 unless specified. Differences and microscopic velocities are order ε², hence the quadratic energy per site is order ε⁴, finite when divided by the macroscopic space-time cell volume in the action. This is an oscillatory sequence, without a smooth finite-frequency charged limit.

Let x be the unit-peak profile, λ its eigenvalue, F_n the four-tick complex Floquet solution normalized by F₀ = 1, θ the angle per four ticks, and Z = 1/mean[1/(e_n e_(n+1))]. Since averaging over z removes the squared phase, the leading predicted acceleration of the normalized mean at small induced field is

    a = γ h² λ mean_x(x²) mean_n(e_n |F_n|²)/(2Z).

The mean at macroscopic time t is approximately a t²/2. At t = 6.4, r = 4 and ε = 1/8 the measured mean is .0018199581. At ε = 1/1024 it is .0018112105. Both agree with the weak-field formula to the displayed precision. The x-dependent standard deviation falls from 8.44 × 10⁻⁷ to 9.27 × 10⁻¹¹. Harmonic 1 gives .0025597292 at the finest setting. Sign and half-amplitude tests match the even quadratic prediction.

For the charged readout let s = −∂ log θ/∂Φ at uniform normalized displacement Φ = 0. The script differentiates the four-tick matrix with λ changed by −2γ e_n Φ λ at first order. Since the field rises quadratically, predict a positive phase lag of s times the final normalized mean divided by three, times the unperturbed phase advance. At r = 4 the measured lag is .000027671 versus .000027469 predicted at ε = 1/8, and .003489487 versus .003489327 at ε = 1/1024. The measured fractional lag goes from 6.127 × 10⁻⁷ to 6.053 × 10⁻⁷, while the macroscopic frequency grows from 7.06 to 900.72. The finite fractional shift does not resolve the divergent clock rate. Both signs of γ give nearly identical lags since source and probe coupling change together.

## Replay and correction

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 verify.py` here. The standard library compiles C++17 in a temporary folder. The first implementation accidentally included Q[b′M] in the charged acceleration. A mismatch in the 25-state phase prediction exposed this. Both final simulations were corrected and rerun. verify.py checks each compiled gradient independently against energy derivatives. At step 10⁻⁵ the relative errors are below 8 × 10⁻⁹ in both models.

The raw columns are case, γ, completed ticks, peak deviation, normalized mean, spatial standard deviation, summed weighted source before γ, W impulse divided by .04, maximum mean force residual, complex charged projection, then the two complex tick-two bins. The JSON reports the corresponding controls. The weak predictions refer to prepared periodic modes on an unforced finite time interval. No absolute gravity scale, universal field normalization, nonlinear long-time bound or local continuum matter theory follows.
