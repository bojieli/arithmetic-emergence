# Continuum return time and discrete checks

The isolated geometry is identical across five runs. With grid spacing 1 the two outer fixed radial cells start at 4799 and the two fixed axial layers at |z|=5599. There is no absorbing layer in these runs. All reduced output is taken at ρ≤160, |z−vt|≤360, with |v|≤.2 over 0≤t≤8,000. A continuum path from radius ≤600 to a wall and then any recorded probe has length at least 8,838 via the cylindrical wall or 8,638 via an endcap. The semilinear homogeneous wave operator has continuum front speed one. For the untruncated launch the Gaussian amplitude at 600 is at most exp(−600²/(2·70²)) ≈ 1.1×10⁻¹⁶ of peak. This estimate neglects the polynomial velocity factor in that far tail.

## Bulk group velocity

For each linearized graph mode with squared mass M² ≤ 1/2 the constant-coefficient discrete vacuum dispersion in the two spatial directions obeys

    sin²(ω dt/2) = (dt²/4) [M² + D(k_r) + D(k_z)],
    D(k) = 4x (1+x/3),   x = sin²(k/2).

Direct differentiation gives D′(k)²/(4D(k)) = (1−x)(1+2x/3)²/(1+x/3) ≤ 1 because the numerator is 1 + x/3 − 8x²/9 − 4x³/9. Thus with Λ = M² + Σ D the squared group speed is bounded by

    |∇ω|² = Σ D′²/[4Λ(1−dt²Λ/4)] ≤ 1/[1−dt²(1/2+32/3)/4].

At dt=.1 this gives |∇ω|≤1.0143. Even this upper bound would travel under 8,115 units within the observation window. This is a far-field bulk plane-wave check. It ignores the cylindrical first derivative near the axis and nonlinear mode conversion. Leapfrog has numerical tails outside the continuum cone and a wider exact stencil dependency. The group bound cannot certify absence of all lattice boundary contamination.

## What the finite boxes change

For an initial point at the origin on the axis the primary sponge starts at ρ=800 and z=−800,2400. The symmetric finite box starts at ρ=1600, |z|=2400. The wider asymmetric box starts at ρ=1600 and z=−1600,3200. A ray returning from the transverse onset to the nominal moving axis meets it at t = 2R/√(1−v²). A ray from the forward axial end reaches it at 2Z/(1+v) and from the rear at 2Z/(1−v). These values omit finite source width and the smooth turn-on of the sponge. They predict an early primary transverse shift and a later shift in both larger boxes. A weak absorber acts over a distribution of distances and its return need not be a single reflected pulse.
