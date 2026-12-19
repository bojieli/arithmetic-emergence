# What advection changes

Use the light graph mass m, v=1/√5, γ=√1.25, Ω₀=γm and k₀=m/2. Each spatial component at launch has axial wave number k₀+δ and transverse wave number p. Its forward free component is multiplied by

    f = (1+D/Ω)/2
    Ω² = m²+(k₀+δ)²+p²
    D = Ω₀ + α v δ

Here α=1 if the envelope is advected, 0 otherwise. The exact free difference with and without advection is vδ/(2Ω). Expanding around the central frequency,

    f₁−f₀ = vδ/(2Ω₀) − v²δ²/(2Ω₀²) + O((|δ|+p)³).

The odd term drops out of the integrated peak. For a Gaussian averaging amplitude over δ with variance Wz⁻², adding advection changes the free forward peak by −v²/(2Ω₀²Wz²) at leading order. Removing advection reverses this sign. The transformed axial momentum γ(k₀+δ−vΩ) starts at δ/γ. Its amplitude-weighted mean therefore changes by v/(2γΩ₀Wz²), giving a small comoving velocity u upon division by m. Converting the velocity change back to the lab divides by γ², giving v/(2γ⁴m²Wz²).

For an independent free check use the whole-space centroid of forward intensity. In Fourier variables its uniform velocity averages (k₀+δ)/Ω against the squared modulus of the forward coefficient times the Gaussian spectrum. The first-order change to f² is vδ/Ω₀, twice that to f. The Gaussian variance is now 1/(2Wz²). Since the axial group-velocity derivative at the center is 1/(γ³m), this reproduces the same leading lab change. [Quadrature](group.py) uses 40 and 64 nodes. The actual measured direct centroid instead samples a narrow off-axis cylindrical slice, includes both temporal polarizations and evolves nonlinearly.

The [primary prediction](protocol.md) uses finite-bandwidth forward peak and curvature ratios, with separate Gaussian fits for axial and transverse width. It keeps the same central phase. The [secondary prediction](odd.md) restores the induced motion by applying a small boost to the already known paired control's complex signal. This approximates a uniform bulk phase gradient. Spatially varying phase and nonlinear feedback from the separating backward pulse are omitted. Both comparisons concern one speed, amplitude and grid.

Run bash replay.sh to verify the frozen files and compute the new scores. To regenerate solutions in a fresh copy omit the generated 1194 and 1195 NumPy files, run bash launch.sh and compile ../../round1186/shape/radial.cpp as radial with the same compiler flags. Run sphere.py then predict_delta.py and odd.py without arguments to regenerate the forecasts. Different machines can alter the final digits. The archived arrays allow replay without these solves.

## Why the direct centroid can be fast

For the phase-only R1174 launch, approximate the field at fixed transverse radius by a common spatial phase times two Gaussians F(z∓vt) of width Wz, rotating at opposite temporal frequencies ∓Ω₀. Let a=(1+1/γ)/2 and b=1−a. Their intensities have centers ±vt. Their cross term is centered at zero and proportional to exp(−η) cos(2Ω₀t) with η=(vt/Wz)². Thus the infinite-aperture intensity centroid is

    x ≈ vt (a²−b²) / (a²+b²+2ab exp(−η) cos(2Ω₀t)).

Even if b is small, differentiating the denominator produces a term proportional to vt Ω₀ b. The detected centroid can exceed the speed of the individual waves. This is redistribution of intensity across a spatial aperture.

When rotation is corrected but advection is omitted, the backward coefficient vanishes at δ=0. The first surviving term is vδ/(2Ω₀), which multiplies the backward envelope by i v(z+vt)/(2Ω₀Wz²) after Fourier inversion. Expanding the centroid ratio through this order gives

    x ≈ vt − [v/(2Ω₀)] (1−2η) exp(−η) sin(2Ω₀t).

The cross integral centered on the forward packet contains the moment of (z−vt)(z+vt) against a Gaussian of variance Wz²/2. This yields the factor 1−2η. Differentiating the oscillatory term gives an O(v) velocity correction even though the backward wave energy is O((Ω₀Wz)⁻²). Adding envelope advection cancels this term. Remaining backward contributions arise at second order in bandwidth.

The [free calculation](early_centroid.py) retains the full dispersion, samples at ρ=10 and implements the moving ±240 aperture. The retrospective [carrier controls](carrier.py) apply these leading expressions and the same free calculation to prior launches. A small maximum-step error does not imply the phase of late oscillations remains accurate. Nonlinear focusing and oscillation shifts become important already within the first 160 time units.
