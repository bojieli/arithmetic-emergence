# Can the generated fifth harmonic travel as a separate Gaussian?

**Partial success.** Choosing unequal incoming speeds reduces the axial spread of the generated mode. Its local intensity is still overwhelmed by other modes. Across 220 exploratory runs at coarse spacing, the largest local purity among runs with at least 85% compactness was 2.20%. Even without a compactness requirement, local purity never exceeded 42.7% in this screen. These endpoint criteria describe this finite search and exclude no other launches.

## Model and protocol

Run `python3 run.py` with Python 3 and a C++17 compiler. The calculation keeps two transverse Gaussians fixed by exact separation in the continuum and evolves the axial and internal coordinates. For axial spacing h = 1/n and periodic internal spacing h², p = 12n², the equation is

    u_tt = Δ_diag u + 0.75 Δ_internal u − (1.2 − 0.1 log |u|²)u.

A forward axial step also advances the internal index by n/2. We use zero axial endpoints ±L, centered differences, a floor of 10⁻¹⁰⁰ inside the logarithm and leapfrog with Taylor startup. The internal character of label r is exp[2πir(s − j n/2)/p] for axial index j relative to center and internal index s. For each of r = 0, 1, 4 we launch the value and derivative at t = 0 of

    a exp(−0.05 γ² d² + iωγ(t − v(x + vM))),
    d = x − v(t − M),    γ = (1 − v²)^(−1/2),
    ω² = 1.3 − 0.2 log a + 0.75 [2 n² sin(πr/p)]².

M is the nominal meeting time. Overlap is already possible at launch. All modes then interact freely, without projection or relaunch in the main simulation. The fifth character is absent to roundoff initially. A coherent neutral input allows 1 + 4 − 0 = 5. Without this input the labels 1 and 4 alone preserve the residue 1 modulo 3. The generated spatial carrier K might approximate K₁ + K₄ − K₀, where Kᵣ = ωγv. This estimate ignores nonlinear shifts and the finite packet bandwidth.

## Measurements

From the Fourier coefficient f of label five we compute the centroid and RMS width weighted by |f|². Compactness measures the fraction of this intensity within five units of its centroid. Local purity measures the fraction of **all** intensity supplied by label five within five units of its own brightest site. These quantities measure different things. Neither is an energy fraction.

We measure K as arg Σ f(j+1)* f(j) divided by h, with * denoting conjugation. The Gaussian velocity estimate is K/√(ω² + K²) using the measured peak amplitude and r = 5. We report the absolute normalized complex overlap with the corresponding Gaussian centered at the measured centroid. This is a fitted shape diagnostic. The centroid speed over the last 20 time units gives a separate transport measurement. A counterfactual copy keeps only the fifth component at two consecutive time slices and continues in the same equation restricted to that character. Its overlap with the full run's fifth component tests whether discarding the other modes changes the spatial waveform, allowing arbitrary global phase and normalization.

## Results

At h = 1/4, M = 16, L = 60 and t = 72 the amplitudes (0, 1, 4) were (1, 0.3, 0.3). Changing velocities from (0, 0.5, −0.5) to (0, 0.2, −0.75) reduced RMS width from 9.10 to 3.43 and increased compactness from 40.3% to 90.8%. Gaussian overlap rose from 0.526 to 0.908. The centroid reached −36.62. Its late speed −0.691 was close to the Gaussian estimate −0.676. The carrier was −2.456 versus the nominal −2.221.

However, this narrow packet contributed just 0.061% of total intensity and 1.07% locally. The isolated copy from t = 44 had overlap 0.754 at t = 72. Extending the run to t = 96 with L = 80 gave width 4.03 and compactness 89.9%, while isolated overlap declined to 0.367. This is evidence of persistent influence from other modes. Changing the incoming speeds to (0, 0.23, −0.74) also gave a narrow, impure output with width 3.82 and 0.85% local purity.

A second design uses co-moving inputs with velocities (−0.6, 0.15, −0.6) and amplitudes (0.5, 0.2, 0.5), M = 20 and L = 68. At t = 80 the measured carrier −0.481 was close to the nominal −0.525 and the speed −0.169 was close to the estimate −0.177. Local purity reached 36.7% and the isolated copy from t = 52 retained overlap 0.920. Width was 7.57 and compactness 48.5%. Changing v₁ to 0.18 gave 38.6% purity and width 7.85. Here labels 0 and 4 overlap from the beginning, so this tests a composite incoming field.

## Numerical checks

Halving the time step at h = 1/4 changed the narrow design's width by less than 0.001. Spatial resolution mattered more.
At h = 1/2, 1/4 and 1/6, widths were 2.12, 3.43 and 3.80, and local purities were 1.42%, 1.07% and 1.06%. The quantitative width remains resolution sensitive. At h = 1/4 a directly initialized fifth Gaussian of amplitude 0.02 starting at −6 retained overlap 0.981 at launch velocity −0.69 and 1.000 at −0.15. Its measured fast speed was −0.645, illustrating lattice dispersion. Maximum relative sampled energy and charge drifts among the named cases were below 0.00009 and 5 × 10⁻¹³, respectively.

The JSON contains full sampled traces for named cases and endpoint summaries for exploratory runs. Each configuration lists n, time subdivision (dt = h²/subdivision), L, input labels, diagonal flag, amplitudes 0 and 1, seed phase, M, launch mask, final time, isolation time, three velocities and amplitude 4. Mask 4 uses the last velocity and amplitude for the directly launched fifth character alone. Screening mixed two endpoint times, 80 and 104, and included adaptive choices and repeated configurations. The purity and compactness cutoffs are descriptive. This finite reduced-model study establishes neither a general optimum nor an arithmetic device.
