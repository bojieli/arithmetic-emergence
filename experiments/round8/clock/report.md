# A moving three-dimensional logarithmic clock

A Gaussian transverse profile gives an exactly reducible family of three-dimensional complex fields. In a prescribed static lapse, the narrowest packet's phase gives **95.12130 cycles**, compared with 95.12203 for a point clock. A second clock obtained from proper time along the measured charge centroid differs from the internal phase. This difference decreases across the widths tested. The pulse family changes conserved charge as well as size. The simulation tests no perturbations outside the transverse ansatz.

## Full field and reduction

Prescribe ds² = −N(x)²dt² + dx² + dy² + dz², N = 1 − 0.25 sech²(x/6). Take a complex scalar Φ obeying

    Φ_tt = N ∂x(N Φ_x) + N²(Φ_yy + Φ_zz) − N²(1−log|Φ|²) Φ / ℓ².

For Φ = ψ(t,x) exp(−(y²+z²)/(2ℓ²)), the transverse Laplacian contributes (−2/ℓ² + (y²+z²)/ℓ⁴)Φ. The logarithm cancels the radial term, leaving

    ψ_tt = N ∂x(N ψ_x) − N²(3−log|ψ|²) ψ / ℓ².

Thus the packet is localized in all three dimensions. The assumption of a fixed transverse Gaussian is dynamically consistent because N depends only on x. It does not establish that a generic perturbed three-dimensional state will remain Gaussian.

In flat space the unit rest Gaussian exp(−(x−x₀)²/(2ℓ²)) exp(iωt/ℓ) has ω = 2 by substitution. Take x₀ = −12, v = 0.4, γ = 1/√(1−v²) and d = γ(x−x₀)/ℓ. The initial conditions are

    ψ = exp(−d²/2 − iωvd),     ψ_t = (Nγ/ℓ)(vd + iω) ψ.

These are a Lorentz boost in flat space and a local preparation in the well. The initial phase gradient is essential. In flat space the phase evaluated at a fixed spatial coordinate advances at γω/ℓ, whereas the phase on the moving center advances at ω/(γℓ). A detector held at one location would measure a different rate.

## Two independent time readings

Use the global phase symmetry charge, with normalization

    q = Im(conj(ψ) ψ_t) / N,    J = −N Im(conj(ψ) ψ_x),
    Q = πℓ² ∫q dx,              X = ∫xq dx / ∫q dx.

The real local potential gives ∂t q + ∂x J = 0. At vanishing boundary flux, Ẋ = ∫J dx / ∫q dx. The initialization gives Q = 2π^(3/2)ℓ² exactly on the whole line, including the boost since γ cancels the length contraction. The same width has the same charge at rest, in motion and in the well. Varying ℓ from 1 to 1/8 reduces Q from 11.136656 to 0.174010. It also changes the potential scale in the equation. This is a family of model parameters, with no fixed-charge width comparison implied.

Stop at the first X = +12 crossing. Unwrap arg ψ(t,X(t)) using successive principal phase differences. Define τ_phase = ℓ Δarg / ω and independently integrate τ_path = ∫√(N(X)²−Ẋ²) dt. No geodesic velocity enters the phase measurement. A signed charge density need not be positive. The largest integrated negative part relative to net charge was below 7.85 × 10⁻⁷, and the maximum |Ẋ|/N was below 0.715 across these runs.

The point-clock prediction follows from e = γ N(−12),

    dt/dx = 1/(N √(1−N²/e²)),      dτ/dt = N²/e.

Midpoint quadrature over 262,144 cells gives T = 50.439168884 and τ = 37.354334925. These are independent of width.

## Results

Values below are two-level second-order Richardson extrapolations of the field simulation. Spread is the absolute change in extrapolated phase time when using the next coarser pair. All times are in model units.

| ℓ | Finest cells per ℓ | Arrival T | τ_phase | τ_path | Phase minus path | Phase spread |
|---:|---:|---:|---:|---:|---:|---:|
|1|128|50.442160|37.350478|37.357176|−0.006698|0.000011|
|1/2|128|50.436609|37.350524|37.351579|−0.001055|0.000009|
|1/4|128|50.438434|37.353242|37.353547|−0.000305|0.000009|
|1/8|64|50.438973|37.354048|37.354126|−0.000078|0.000141|

Transit relative to the point clock changes sign between widths 1 and 1/2. The narrowest extrapolated arrival differs from the prediction by −0.000196 with a 0.000143 spread. The finest raw narrow-packet result was T = 50.443914 and τ_phase = 37.358723. Extrapolation materially affects the comparison. The small residuals should not be read as a proof of a nonzero limiting anomaly. The narrowest phase time spread corresponds to about 0.00036 cycles.

In flat controls at ℓ = 1/2, a stationary packet evolved for 60 units gives τ_phase = 60.00000006. The boosted packet reaches +12 at T = 59.99999653 and gives τ_phase = 54.99090508, compared with 60√0.84 = 54.99090834. Both give Q = 2.784164. These checks distinguish the moving phase measurement from a stationary rate.

## Numerical checks

Run `python3 run.py` with Python 3.9+ and C++17. The driver compiles the embedded solver in a temporary directory and writes all 33 trials to `results.json`. Use h = ℓ/m with m = 8,16,32,64 and, except at the smallest width, 128 in the well. Use zero boundary values at ±28, face-centered lapse in a flux difference, centered leapfrog, a second-order Taylor start, Δt = h/2 and a floor of 10⁻²⁷⁰ on the argument of the logarithm. Charge uses the centered time derivative. Its total equals the half-step bilinear charge by spatial summation by parts, since the potential kick is parallel to ψ. The corresponding spatial current uses neighboring samples and the face lapse. Position crossing and last phase increment are interpolated linearly in time, the moving complex amplitude cubically in space, and the proper-time rate by trapezoids.

Monitor the integrated three-dimensional energy

    E = (πℓ²/2) ∫ [ |ψ_t|²/N + N|ψ_x|² + N(4−log|ψ|²)|ψ|²/ℓ² ] dx.

The maximum relative charge drift was below 7.0 × 10⁻¹⁴ and the largest relative energy drift below 1.88 × 10⁻⁴. The center amplitude stayed above 0.969, and the largest observed phase increment was below 0.114 radians. Increasing the half-box to 44 at m = 32 changed the reported times by less than 2 × 10⁻¹². Halving the time step at fixed m = 32 shifted arrival by roughly 0.0072, indicating temporal and spatial errors partially cancel. We extrapolate combined refinement via (4F_m−F_{m/2})/3. The spread is a numerical sensitivity estimate, without a guaranteed error bound.

The lapse, logarithmic interaction, clock calibration and transverse sector are specified inputs. This is a propagation and timing test on a prescribed background. It does not establish gravitational backreaction, electromagnetic charge, or a derivation of the metric.
