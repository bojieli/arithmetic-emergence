# Can a fixed passive coupler extract the traveling sum?

## Constructed apparatus

This experiment adds an initially empty copy v of the nonlinear field u. Both satisfy the same logarithmic wave equation. We couple them over a fixed interval along the propagation axis x. The coupling is local in x, and explicitly **nonlocal around the internal circle**. At each axial site, P₅ is the orthogonal discrete Fourier projector onto exp(2πi5s/p) in internal index s. We set

    B(x) = λ cos²(π(x−c)/(2R)) [(1−ε)P₅ + ε Id]    for |x−c| < R

and zero elsewhere. The accelerations acquire opposite contributions −B(u−v) for u and +B(u−v) for v. This is reciprocal, static coupling. For λ ≥ 0 and 0 ≤ ε ≤ 1 the extra energy ½〈u−v, B(u−v)〉 is nonnegative. There is no external switching, field replacement or readout-conditioned evolution. The fields exchange energy, with no external power term in the equations.

This apparatus assumes the desired label five in advance. At ε = 0 only this character can drive v. A pure character has constant internal modulus, so the receiver stays in that sector by symmetry. Perfect purity is therefore imposed by the ideal coupling. The tests concern how much intensity is transmitted, whether it moves beyond the layer, whether it remains concentrated and what happens when the other characters can also drive the output.

## Protocol

Run `python3 run.py` using Python 3 and a C++17 compiler. Each field obeys

    u_tt = Δ_diag u + 0.75 Δ_s u − (1.2 − 0.1 log |u|²)u + coupling.

The two transverse Gaussian factors have been separated. The axial spacing h = 1/n gives p = 12n² internal sites of spacing h². Each positive axial step also advances the internal index by n/2. The input field begins with characters exp[2πir(s − j n/2)/p] for centered axial site j, labels r = 0, 1, 4, amplitudes a = 1, 0.3, 0.3 and velocities vᵣ = 0, 0.2, −0.75. The axial launch value and derivative at t = 0 come from

    a exp(−0.05 γ² (x + 16vᵣ − vᵣt)² + iγω(t − vᵣ(x + 16vᵣ))),
    γ = (1 − vᵣ²)^(−1/2),    ω² = 1.3 + 0.75 [2n² sin(πr/p)]² − 0.2 log a.

Both fields evolve on all internal sites using leapfrog with a Taylor startup, step h²/subdivision, zero axial boundary values at ±L and logarithm argument floored at 10⁻¹⁰⁰. The JSON records configurations as n, subdivision, L, end time, λ, ε, c, R and neutral amplitude. A 24-case exploratory screen at h = 1/2 guided the choice λ = 0.6, c = −20 and R = 6 for finer tests.

We use integrated squared field amplitude as intensity. Yield divides the output fifth harmonic's intensity by total input intensity at launch. Purity divides the same numerator by current total output intensity. Neither measures energy efficiency. We track the centroid, RMS width and intensity fraction within five units of that centroid for the receiver's fifth mode. The shape measure is absolute normalized complex overlap with a boosted Gaussian centered there, fitted using peak amplitude and mean neighboring phase increment in the compensated character basis. Speed uses centroid displacement over the final 20 units.

## Findings

At h = 1/4 and t = 96 the ideal coupler yielded 0.0191%. Of this component, 99.89% lay beyond the output edge x = −26 and 92.46% within five units of the centroid x = −47.60. RMS width was 3.44 and fitted Gaussian overlap was 0.941.

As the unwanted coupling strength increased from 0.1% to 0.3% to 1% of the selected coupling, receiver purity fell from 99.96% to 99.68% to 96.74%. At 1% leakage the fifth-mode yield was 0.0189% and compactness was 91.99%. A nonselective local spring (ε = 1) actually gave higher fifth-mode yield of 0.0511%, accompanied by just 1.71% purity. The receiver can generate modes internally when several inputs reach it. The advantage of selectivity here is the suppression of unwanted signals.

Disconnecting the spring gave exactly zero receiver field. Omitting the neutral input with ideal selection left the output intensity below 10⁻¹⁶. In this control labels 1 and 4 preserve residue 1 modulo 3 and cannot source label 5.

## Numerical limits

The late speed was −0.596. Extending the box from ±74 to ±108 and evolving to t = 132 gave centroid −68.87, compactness 92.67%, yield 0.0191% and speed −0.591. Changing the coupling to λ = 0.65 and center to −21 gave yield 0.0218% and compactness 92.68% at t = 96.

The base run's maximum sampled relative energy and charge drifts were 2.18 × 10⁻⁶ and 4.91 × 10⁻¹⁴ or smaller. Halving the time step changed the centroid by 0.015 and yield by less than 0.05% relative. Coarsening to h = 1/2 changed the yield to 0.0321% and width to 1.27. Quantitative spatial convergence remains unestablished. This is a conditional transport result for a designed internal harmonic selector in a reduced nonlinear model. A device consisting only of short-range interactions along the internal coordinate remains untested here.
