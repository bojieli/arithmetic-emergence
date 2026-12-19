# Predicting individual waves from the source history

## Derivation

We hold the nonlinear model and compensated Gaussian drive fixed as in [round 80](../../round80/ramp/report.md). Each drive has one normalized rise function f(x), where x=n/R ranges from zero to one during the ramp. We measure departures from the steady periodic response after the source has finished rising.

For a linear oscillator with angular frequency ω per tick, the residual amplitude relative to its static displacement is

    A = |∫₀¹ f′(x) exp(iωRx) dx|.

This follows by adding infinitesimal changes of the equilibrium displacement. Each change df launches a cosine of that amplitude with the same frequency and a phase set by its launch time. Writing s=ωR, the two choices give

    f(x)=(1−cos πx)/2       A=|π² cos(s/2)/(π²−s²)|
    g(x)=x−sin(2πx)/(2π)    A=|8π² sin(s/2)/(s(4π²−s²))|.

Thus f removes the fundamental at 1.5 periods. At two and three periods g removes it instead. Rounding the rise time to eight-tick multiples leaves small residuals. These formulas approximate the slowly varying envelope. We test the complete trajectory separately.

For spatial mode k along the x axis, the positive Laplacian eigenvalue is λ=4 sin²(5πk/N)+sin²(πk/N). Linearizing about the spatially alternating oscillator U with time step h yields the forced recurrence for unit drive

    vₙ₊₁ = [2 − h²(λ + 0.8 − 0.2 log|Uₙ|)] vₙ − vₙ₋₁ + h² f(n/R).

The product P of four homogeneous transfer matrices sets ω=arccos(tr(P)/2)/4. In the stroboscopic measurement every eighth tick, the static response to unit forcing is h²(y−1)/(xy−1), where x and y are one minus the first two coefficients multiplying vₙ in this recurrence. The two equations solved here are x·v₀+v₁=h² and v₀+y·v₁=h², using v₋₁=v₀ and v₂=v₁ by reflection. The absolute modal scale follows by multiplying this response by the cosine projection of the source.

The prediction starts at rest and iterates the linear equation. The measured signal comes from a separate nonlinear three-dimensional CUDA evolution. The detector averages each yz plane, projects it on cos(2πkx/N), divides by the predicted static scale and subtracts one. We compare all 513 consecutive eight-tick samples starting at the end of the ramp. No scale, phase or frequency is fitted to that trajectory. For the separate amplitude test, the sine and cosine coefficients at the predicted frequency are measured by least squares. The [protocol](protocol.md) fixed thresholds and the ramp lengths in advance.

## Findings

Across all four sizes and six ramps, the largest first-mode trajectory RMS discrepancy was 4.55 × 10⁻⁷ of the static response. The second and third modes stayed below 3.97 × 10⁻⁷ and 3.60 × 10⁻⁷. The largest first-mode error in the approximate amplitude formula was 3.32 × 10⁻⁶. All tests passed the prescribed 0.001 bound.

For a rise lasting 1.5 periods, f left a first-mode amplitude 176 to 202 times smaller than g. At two periods g was better by a factor of 106 to 644, and at three periods by a factor of 142 to 227. Which function suppresses the wave therefore depends on the duration, even though g has smoother endpoints in every comparison.

The spatial gradient combines many modes. At 1.5 periods the late temporal RMS fluctuation of the far gradient was only 1.42 to 2.09 times smaller with f. At two periods g reduced it by factors of 3.85 to 5.39, and at three by 5.66 to 6.64. Persistent finite-volume bias remains. Even after reducing the first mode by over 160 times at N=400 with the three-period rise, the worst late far-band gradient error changed from 8.94% to 7.78%. The measured inverse-square accuracy depends on both the static spatial response and the switching history.

## Replay

Run sh replay.sh for all archived calculations. Each binary follows the order in its log. One trajectory stores 513 plane-average observations at N/2+1 x positions, then 512 eight-tick averages of three rays with 122 samples each, all in little-endian binary64. The arithmetic preserves the field's counter-independent and reflection-symmetric sectors. In a separate folder with no .bin files, sh launch.sh regenerates nonlinear trajectories via SSH to cloudml on CUDA GPU 0. theory.py specifies the predictive equations and ramp lengths. The experiment imposes a signed source and an ordered background. It predicts externally induced scalar waves only.
