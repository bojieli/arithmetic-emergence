# Backreaction at a specified time

Take a neutral wave η cos(px−ωt), ω=cp. The full quadratic continuum force is −γβW(2u Δu+|∇u|²). Its value on the incident wave is

    γβW η²p² [1/2 + (3/2)cos(2px−2ωt)] .

With zero initial change and zero initial time derivative, the spatial mean at t is B=γβWη²p²t²/4. The demodulated positive temporal part of the second harmonic is H=i3γβWη²p²t/(8ω). In a slowly changing uniform mean, the phase advances relative to vacuum by (β/α)γω times the integrated mean. The resulting demodulated quadrature of the fundamental is approximately Φ=(β/α)γωBt/3. The uniform bias changes sign with γ while this phase is even in γ. All three responses vanish at the same order in the smooth blend. Use |B|, |H| and Φ with γ=.032 as reference scales.

## Separate finite-mesh calculation

Write the field as a real part of A exp(ipx), plus a mean b and a real part of h exp(2ipx). Include the actual signed coupling and take the positive input amplitude. Let E₁ and E₂ denote the interaction eigenvalues of the first two harmonics and D₁,D₂ the neutral filters. Set

    X = γ E₁ D₁²,    Y = γ(2E₁+E₂) D₁² D₂.

Evolve the carrier A by the free recurrence with initial magnitude η. The second-order equations have forcing X |A|²/2 for b and Y A²/4 for h. Separately evolve two third-order first harmonics with forcing 2X b A and Y h conj(A)/2. The nonlinear saturation first changes the quadratic force at fourth order. The stabilizer first contributes at fifth order. These terms are retained in the real-space run. Every perturbative term starts with two zero time slices.

For each complex spatial amplitude u use the positive temporal projection at a strobe j,

    [uⱼ₋₁−conj(z)uⱼ] exp(iθj/4)/[z−conj(z)],

where z and θ refer to that harmonic's own free predecessor and four-tick angle. This removes free phase and separates the positive branch. It does not remove a finite-grid mismatch between the second-harmonic angle and twice the fundamental angle. The latter mismatch accumulates with observation time and is a reason to compare the discrete and continuum forecasts separately.
