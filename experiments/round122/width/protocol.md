# A prediction for the width dependence of the delayed probe

The R119 plane-wave phase forecast underestimated the measured response. At d = 48 almost all the shift survives a change of coupling sign and disappears at zero coupling. An exploratory free Gaussian calculation at width 5 predicts the measured phase within 1.3%. The formulas below and all predictions for additional widths are fixed before observing those new widths. The original width is a reference only.

Use the existing R119 and R121 source and probes with launch time 320 and d = 48. Vary only the physical probe envelope width s through 3, 4, 5, 6, 7.5, 10. The truncated initial probe stops at three widths. Use the cubic and both edge laws, time and GPU permitting. Record the positive and paired readouts from each full trajectory. Include the source-free controls at every width, opposite probe signs, the neutral-only source intervention and γ = 0. Require reproduction of the original width-5 central phase to .1%. Use no measured response to fit the other amplitudes. Preserve the fixed averaging window, apertures, intensity-centroid radius and background.

## Predictions

The Gaussian continuum calculation is only an approximation to the lower magnetic band. Its input is the unmodulated probe frequency m, c² from R109, the analytic source strength J₀ in R111 and the initial Gaussian width. In particular the initial derivative is set by the carrier frequency m for all spatial modes. It is not adjusted to match the frequency at each momentum. In the absence of a scalar field the Fourier solution is

H(p,t) = cos(ωt) − i m sin(ωt)/ω,   ω²=m²+c²p².

The spectral envelope f(p) = exp(−s²p²/2) multiplies H. At first order a constant δ = γΦ changes ω to (1−δ)ω. The phase coefficient is minus the imaginary part of the ratio of aperture integrals of −f ω∂ω H and f H. A radius-one spherical average contributes a factor 3j₁(p)/p to both radial integrands.

For a weak linear potential Φ = Φ₀ + G W, the symmetric interaction in the cubic rule gives a term iγG [2c²p_W + 2ω² ∂/∂p_W] in Fourier space. The edge rule has the same long-wave action on a linear gradient. The first derivative of the probe with respect to γG is i p_W f V, where

V(p,t) = 2 ∫₀ᵗ sin[ω(t−u)]/ω × [(c²−s² ω²) H(p,u) + c² ω ∂ω H(p,u)] du.

Writing B(r) = ∫ p² f H j₀(pr) dp and Q(r) = −∫ p³ f V j₁(pr) dp, the first variation in position space is (W/r) Q(r). The intensity centroid per γG in a ball of radius 15 is

(2/3) ∫₀¹⁵ r³ Re[B* Q] dr / ∫₀¹⁵ r² |B|² dr.

The phase slope uses the apertures centered at W offsets ±2. The source gives Φ₀ = J₀/(4πc²d) and G = −Φ₀/d. The code integrates each endpoint separately, then averages updates 33–40. It neglects the carrier modulation of the scalar potential, finite lattice distortion of dispersion, tapering, radial departures from a linear gradient, nonlinear interactions, higher bands and direct source tails. Compare 100 and 200 panel quadratures.

## Criteria

On the five new widths expect phase magnitude to peak at width 4 and subsequently decline. The centroid magnitude should instead increase with width. Predict the positive coupled paired phase within 10% of the stored forecast at every new width, and normalized RMS relative error below 15% for both slope and centroid across those widths. Compare failures to the neutral-only intervention and γ=0 controls. Report whether a constant plane-clock prediction would do as well. This is a finite-time probe response, not a measurement of asymptotic free fall.
