# Can a reversible integer wave reproduce a prescribed clock law?

**Yes for this family of refined grids.** Between x = −12 and +12 the finest simulated pulse takes 27.51904818 coordinate units. The optical prediction is 27.51871112. Their difference is 0.00033706. The synchronized endpoint clocks read 27.03298731 versus the predicted 27.03265621. Both clock and propagation laws are supplied. The test concerns their compatibility under finite precision.

## What the clock law predicts

Choose fixed rods and a static metric ds² = −N²dt² + dx² with N(x) = 1 − sech²(x/6)/4. The coordinate is normalized by clocks far from the dip. Stationary clocks obey dτ = N dt. A null ray takes

    Δt = ∫₋₁₂¹² dx/N(x) = 24 + 4√3 atan(tanh(2)/√3).

This follows by substituting tanh(x/6). Both endpoint rates equal N(12) = 0.982337293787. Multiplying the coordinate interval by this rate gives the reading difference on stationary endpoint clocks synchronized at t = 0. This is also the elapsed time on a single such clock over the same coordinate interval. A null path itself has zero proper time.

## Dynamics and detector

For the minimally coupled scalar set E = φₜ/N and B = −φₓ. The equations are Bₜ = −∂ₓ(NE), Eₜ = −∂ₓ(NB). In the right-moving sector NE = NB obeys advection with speed N. Thus two detectors see identical NE traces translated by the optical interval, without a short-wavelength approximation. The experiment uses this first-order field system. On a periodic grid it permits a nonzero spatial mean of B, so φ need not be single-valued there.

Use h = 1/m, Δt = h/2. Store E on sites at integer times and B on spatial and temporal half steps. Let q = 2ᵇ−1, Q = 2ᵖ, c(x) = nearest integer to Qv(x)/2 and Rₓ(u) = nearest integer to c(x)u/Q, with final ties toward zero and u the centered residue. The matched wave uses v = N. The two updates are modulo q.

    B'ᵢ₊½ = Bᵢ₊½ − [Rᵢ₊₁(Eᵢ₊₁) − Rᵢ(Eᵢ)]
    E'ᵢ   = Eᵢ   − [Rᵢ₊½(B'ᵢ₊½) − Rᵢ₋½(B'ᵢ₋½)]

Each is a reversible shear. Reversing their order and signs restored the integer states exactly in every run. There were no forward wraps in the reported cases. These waves test integer quantization in the centered regime. The arithmetic rules remain invertible for wraparound, whose continuum interpretation is outside the test.

Use f(x) = max(0,1−(x+16)²/4)⁵. Before rounding to nearest integers multiply the following profiles by floor(q/16).

    E(x,0)       = f(x)/v(x)
    B(x,−Δt/2)   ≈ f(x)/v(x) + (Δt/2) f′(x)

The second line uses the backward Taylor start. Only local coefficients enter the preparation. No integrated optical distance is used. The periodic interval [−56,56) prevents the alternative path reaching a detector by t = 40. Its minimum distance from the support is 82 and the numerical domain of dependence reaches at most 80 plus one mesh.

At each endpoint compute Σ t E² / Σ E² over the same full window [0,40], then subtract the two centroids. A constant detector gain v cancels. This is a waveform timing measurement. It need not track causal onset, particularly when quantization destroys the shape. All continuum reference pulses in this study reach both detectors within the window.

## Measurements and cost

Use b = 6 + 3 log₂m and p = 3 + 2 log₂m. The timing target is independent of these choices.

| m | b | p | Coordinate transit | Absolute error |
|---:|---:|---:|---:|---:|
|4|12|7|27.69103101|0.17231989|
|8|15|9|27.60151757|0.08280646|
|16|18|11|27.53938561|0.02067449|
|32|21|13|27.52415243|0.00544131|
|64|24|15|27.52002256|0.00131144|
|128|27|17|27.51904818|0.00033706|

The m = 128 midpoint integral from sampled clock rates was 27.51871115. Forward propagation used 14,336 sites, 10,240 time steps, 10,241 samples per detector and 293,601,280 component updates. The two packed dynamical arrays would take 774,144 bits, excluding coefficient tables and temporary storage. The executable uses signed 64-bit words. Reversal doubles the update count. Refinement costs O(m²) updates and O(m log m) packed bits. These are sufficient resources for this protocol. No optimality is claimed.

**Controls at m = 64.** With high precision, v = 1 gave 24.00080124 and v = N² gave 31.82961768. Both share the matched model's far-field speed. With v = N and high state precision but p = 5 the transit was 27.54917016. At fixed b = 9 and p = 17 the centroid difference fell to 8.48842019, a failed timing signal. At b = 5 the initialized state has maximum magnitude one. Every flux rounds to zero because c ≤ Q/2 and ties go toward zero. The code verifies the first step is identical. Neither detector registers a pulse. Invertibility and a common asymptotic speed alone are insufficient.

## Why increasing precision helps

Consider the real linear update using the quantized weights α = c/Q at sites and β = c/Q at half sites. In variables e = √α E and b̃ = √β B it reads b̃′ = b̃ − K e, e′ = e + K* b̃′ with K = √β D₊ √α and D₊ the unscaled forward difference. Since ‖K‖ ≤ 1 the conserved form ‖e‖² + ‖b̃‖² − Re⟨b̃,K e⟩ controls both fields uniformly. This is a stability estimate for the linear comparison, without asserting energy conservation after integer rounding.

In normalized fields each rounded step adds O(1/q) spatial RMS error. To compare smooth continuum samples with quantized coefficients, multiply each reference component by (v/2)/(c/Q) at its own location. This changes it by O(1/Q) and recovers the exact flux in the linear comparison. The change to a time difference is only O(h/Q). Taylor expansion of the centered staggered scheme then gives one-step residual O(h³ + h/Q). Including the start and summing over O(m) stable steps gives spatial RMS error O(h² + 1/Q + m/q) before wraps. The argument can be applied on an extended smooth domain containing the detector pasts. At the chosen scaling this is O(h²), hence even the crude pointwise bound in one dimension is O(h^(3/2)). The observed near-second-order centroid trend is empirical. A finite fixed q has no comparable guarantee.

Run `python3 run.py` with Python 3.9+ and C++17. It compiles `pulse.cpp` in a temporary directory and writes `results.json`. Coefficient generation, initialization and measurement use floating point. All forward and inverse updates use integers.
