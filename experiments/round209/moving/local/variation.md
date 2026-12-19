# Separating clock changes from observer changes

An exact radial boosted scalar has rest field u(τ,ξ), rest clock F(τ)=−arg u(τ,0), and moving phase age B(t,x)=F⁻¹[−arg U(t,x)]. Assume a smooth, increasing inverse and an unambiguous phase lift. Center time at the preparation focus. Write Γ=(1−v²/c²)⁻¹ᐟ². Along a perturbed trajectory x=vt+εf(t), the transformed coordinates are τ=t/Γ−Γvεf/c² and ξ=Γεf. At ξ=0 the rest spatial derivative vanishes. Hence

    B = t/Γ − Γvεf/c² + Γ² ε² f² K(t/Γ)/2 + O(ε³)
    K = −Im(a)/F′,   a = uξξ/u.

For any sampled subinterval with ends i,j let Δ denote the endpoint difference and let P be ΣΔt √(1−(Δx/Δt)²/c²). Taylor expansion gives

    ΔB−P = ε²/2 [Γ² Δ(f²K) + Γ³/c² Σ(Δf)²/Δt] + O(ε³).

Thus first-order sensitivity of this residual vanishes for every path perturbation in the calibrated idealization. A small timing mismatch alone is a poor way to establish that a velocity estimator is measuring the right center.

For unknown phase, the H calibration in phase.md adds an error if the path starts off-center. Write F′=−Im(uτ/u) and H₀=Re(uτ/u)/F′. The laboratory log-derivative at the initial location is Γ(uτ/u−v uξ/u). At fixed τ, its H ratio has derivative −v(Re a + H₀ Im a)/F′ in ξ. Provided H₀′ is nonzero, the inferred starting age changes relative to the correctly lifted phase age by b ε fᵢ, where

    b=−Γv(Re a + H₀ Im a)/(F′H₀′).

Holding the resulting phase offset for all later readings, the residual gains a linear term ε b fᵢ (F′ᵢ/F′ⱼ−1). For a real rest spectrum focused at t=0 the function F′ is even, so this linear term also vanishes over a focus-symmetric interval. This cancellation need not hold at intermediate times.

## Tests and boundaries

Use 96-point radial quadrature on the same rest spectrum to check both derivatives by centered finite differences in displacement ε=.001,.0005 for signed v=.20,.35,.275,−.20. Use constant offset, linear tilt f=t/4.95 and bend f=sin(π(t+4.95)/9.9). Use times −4.95 to −4.05, −.05, 4.05 and 4.95 with the original Δt=.1. These are ideal continuum predictions given the assumed boost, independently of the GPU dynamics. Compare centered variations at ε=.02 on free finite boxes d=2,4,8 L60 and d=8 L120 for both launch families along the nominal center, using the existing measured reference, cubic spatial interpolation, phase lift by the rest trace and H calibration separately. Report misses without selection, including finite step and image errors. A centered difference need not converge smoothly under piecewise-linear temporal inversion.

## Adversarial control

If only elapsed endpoint phase is used and there is no winding ambiguity, a path bending between fixed endpoints has the same clock reading. Proper time is maximized by the straight path by strict concavity. Therefore a reading less than the proper time on the straight line can sometimes be matched exactly by fitting a bend after observing the full trajectory. This is an intentionally invalid procedure for independent clock validation. Use the previously frozen local complex line and fit a single positive-amplitude bend with sign chosen by the inferred velocity. Preserve both endpoints and the unknown-phase starting estimate. Search to b=1.5 displacement units or the aperture limit. Require all speeds subluminal. Target the observed elapsed endpoint age by bisection, and report all other criteria independently using the complete bent trajectory. Compare with the original straight estimate. Use every available direct local record and the d8 L120 free clocks. Recheck enclosure on the direct local records with full axial sphere inventories. The existing d8 sums do not cover the bends, so report timing only for that set. Predict at least one translated control can pass the fitted endpoint criterion despite an originally failed clock. Retain all other failures, especially the relative delay history. No bend is allowed in the primary tests.
