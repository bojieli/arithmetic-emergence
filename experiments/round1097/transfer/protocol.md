# R1097 · Blind degree-four transfer

Before any degree-four trajectory. Test the archived R1090 prediction4.py with unchanged μ, effective source, dt and analytic radial functions. No fitting of source charge or exterior radius. Use the R654 selected Gaussian and uniform W as in R1090. Restrict to infinitesimal angular response. Internal displacement and velocity use the R1087 polarization and the reduced radial shape r (r/30)^4 exp(−r²/1250), started at 30,000. Integrate to 150,000 with h=2 and dt=.2. Read signed projections of the reduced field every 2 and phase-space norms every 50.

Primary case uses absorption from 800 to 1,200 so both predicted lines and their radial support fit inside. Compare the original 400–800 absorption, independent R1090 polarization on the wide domain, and the vacuum-linearized tangent on the wide domain with unchanged nonlinear background. The vacuum tangent should disperse. No feedback from tangent. The original 400–800 sponge may damp the upper state.

Primary score uses [40,000,150,000). Choose the two highest positive-frequency local maxima in summed Hann-windowed Fourier power over radii 120 and 160, using R1090 zero padding and local frequency refinement. Order the two by frequency. Require all of the following for a successful spectral transfer in the primary case.

* Each frequency within .00012 of .4145799224 and .4149359404 respectively and both below the leapfrog vacuum threshold.
* Beat period 2π/Δω within 6% of 17,648.506. Second spectral amplitude at least 10% of the first.
* At radii 40,80,120,160,200,240 the absolute complex cosine against each six-point analytic reduced radial vector must exceed .98. After dividing each complex vector by its own radius-120 value, both 160 real components must be positive. At 240 the lower component stays positive and the upper component goes negative. Record whether the upper sign changes already by 200.

Separate temporal target. The squared phase-space norm inside 100 divided by launch norm squared should have a best sinusoid period within 6% of 17,648.506 with R² ≥ .40, using R1090 intercept, linear trend and one frequency searched over 1–600 cycles per million. Fit amplitude, phase and linear trend at the fixed theoretical period on [40,000,100,000) and predict [100,000,150,000). Expect lower RMS than the training mean. Compare with the wrong degree-three fixed 9,421 period using the same fitting rule. Report separately from spectral result even on failure.

Controls. Expect independent polarization to pass the spectral test and the vacuum tangent to fail it, with median vacuum amplitude inside 300 over [130,000,150,000) under 5% of the wide interacting value. Report the same tests for smaller domain as sensitivity without demanding a pass. Use no controls to retune the primary result.
