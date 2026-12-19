# Is the clock discrepancy caused by the small ring?

Enlarging the axial ring from 9 to 289 sites leaves a large discrepancy in the held-out probe. At tick 20 the relative waveform error of the fixed-gap clock model increases from 27.76% to 33.37%. By tick 96 it is 41.95% on the smallest ring and 57.83% in the infinite-axis limit. Returning waves can change individual readings substantially. They cannot explain away the failure of this calibration.

## Holding the local experiment fixed

Use the round 43 graph with x,y modulo ten and z modulo five. X advances x and Y advances y while adding x to z. W advances w on a ring of length L. The real field on the symmetric six-neighbor graph satisfies
$$
U_{n+1}=2U_n-U_{n-1}+0.04[\Delta_G U_n-U_n+0.1U_n\log U_n^2].
$$
Prepare both slices at 0.5 with the same added axial profile $1.5e^{-w^2/2}$ for $|w|\le4$, zero excess elsewhere. This exactly embeds the original source, adding only background sites. The control omits the excess. The source extends uniformly over transverse directions.

The tangent equation in a transverse mode of negative Laplacian eigenvalue K has axial acceleration $\Delta_W v-(s+K)v$, where $s=0.8-0.1\log U^2$. Denote the reference coefficient by r. Uniform one-step perturbations of size $\pm10^{-5}$ calibrate s and r from the local derivative. We test two forecasts.

- Treat K as part of a fixed clock gap and scale all squared reference gaps by the factor measured with the uniform probe. This predicts $s(r+K)/r$.
- Treat K as a spatial contribution. An additive restoring force predicts $s+K$.

The exact difference $K(s/r-1)$ contains no ring size. At the source center initially the calibrated ratio is 0.83941 for K zero, versus 0.92705 for the hidden mode $K=1.03355201086$. These are ratios of lattice-corrected frequency gaps. The hidden mode is $V(x)\sin(2\pi z/5)$, with five-periodic V determined by power iteration. The other modes use K four and eight. The same hidden eigenvector repeated on larger transverse graphs gives residual below $10^{-13}$ for all five tested sizes up to side 1,000 and hidden period 500. This repeats the same wavelength and does not sample new longer modes.

## Causal control

Launch a unit axial tangent impulse at −2 with zero previous field and receive at +2. Record the waveform error in relative Euclidean norm. Separately launch two quadratures uniform in W, starting at one with previous value $\exp[-2i\arcsin(0.1\sqrt{r_0+K})]$, and read the unwrapped phase at zero. The travel statistic is the time centroid weighted by squared detector amplitude, with tick size 0.2.

On the integer cover of the ring, additional profile copies start at distances at least $L-6$ from either receiver. Additional impulses are at least $L-4$ away. A one-tick update can traverse at most one edge. For every $t<L-6$ the observed histories thus agree exactly with the unwrapped experiment. All nine sizes passed this comparison. Rings of length 105, 145 and 289 agreed identically through tick 96.

At tick 20 without returning waves the hidden phase shift is −0.31665 radians against the fixed-gap prediction −0.66538. The travel centroid shift is +0.09662 against +0.19931. At tick 48 the centroid shift is +0.06870 on the nine-site graph and −0.08631 on the unwrapped axis. Even on the unwrapped axis the centroid changes sign between ticks 20 and 32. This statistic depends on dispersion and observation window.

Run `python3 run.py` to regenerate `results.json`. The script checks four probes across seven windows and nine axial sizes. The largest additive waveform error is below $1.43\times10^{-7}$. One small ring reaches field magnitude $4.12\times10^{-8}$ where the finite perturbation exceeds the local background. Repeating the fixed-gap calculation with analytic derivatives changes relative error by at most $1.02\times10^{-7}$. Repeated runs yielded identical files.

This excludes finite axial size as the cause of the fixed-gap failure in the stated test. A conformal dispersion model with equal time and spatial scale factors gives the same prediction as an additive coefficient when K is spatial. The experiment leaves this ambiguity intact. It does not test a new many-source state, independent species or an emergent long-wavelength limit.
