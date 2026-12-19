# R260. Transport of an off-axis neutral beam

R252 and R254 infer an apparent inward normal from fitted sheet arrival times. A separate prediction is that a localized beam carries transverse momentum and that its energy centroid moves toward the emitter. Use the R250 projected action in the original full side-120 box without imposing transverse reflection. The charged source has amplitude .05 and width 12 and evolves from time zero. At time 40 launch a standing real beam of amplitude ±.0002 with identical perturbation on both slices,

    exp(−ρ²/(2·6²)) exp(−ξ²/(2·3²)) cos(ξ),   ξ=W+20,   ρ²=(X−16)²+Y².

Use the R252 taper independently on both envelopes and periodic signed coordinates. Evaluate the signed pair difference divided by .0004 and by the free four-step factor. The source evolves during propagation. Use matching vacuum trials without a charged source. The zero-coupling control is exactly free propagation at fixed initial conditions for this neutral pulse except for its stabilizer. Use an opposite transverse offset −16 and a half coupling test at d1. The primary settings are d1 and d2 at γ=.032. Aim for both within the GPU allocation. Do not infer a continuum limit from this pair.

## Independent forecast

Before the microscopic runs, predict the sign from the radial background integral. Write p=γ² α₃ S/α₂ with S=m̂₀ B₀ as in R252. In the leading ray approximation a parallel ray launched at (x,y) has angle ∫∂ₓp ds and displacement ∫(40−s)∂ₓp ds at W=20, on W=s−20, t=40+s/c. Average over the initial intensity. The estimate ignores diffraction, transverse frequency spread, amplitude variations from the changing potential and details of detection. Predict a negative X angle and centroid change for +16, a positive pair for −16, Y changes below 1% of the X pair and a factor of four for the coupling change within 2%. Require X effects above 100 times their vacuum absolute offsets. Score agreement of angular magnitude to 40% of measured size at d2. Retain centroid disagreement separately. A second independent finite-beam calculation will propagate the weak continuum equations. Its forecasts will be frozen before examining beam data. No unmodulated sheet results will calibrate either forecast.

## Readout

At W=20 integrate over the full plane in a ±10 gate about 40/v_g for the carrier. Repeat at ±7 and ±5. Use centered time and spatial derivatives of the signed-pair field u, with τ=∂ₜu/c, i=∂ᵢu and c the R252 bare long-wave speed. The observables are

    θₓ = Σ wx / Σ[(τ²+w²−x²−y²)/2],
    ηₓ = Σ(−τ x)/Σ(−τ w),
    Cₓ = Σ(X−X₀)(−τ w)/Σ(−τ w).

Here w,x,y in products denote derivatives and the sums include both space and time. The centroid uses displacement modulo the periodic side. The numerator of θₓ uses w times x. Analogous definitions apply to Y. Report widths, net axial energy-flux change and gate sensitivity with the vacuum subtraction. The tensor formulas are those of a continuum scalar applied as diagnostics. They are not exact interacting lattice currents. The measured deflection is an integrated quantity at the detector plane, distinct from a signal front, a trajectory of an individual quantum and a claim of a common spacetime geometry.
