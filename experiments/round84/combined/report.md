# Can a fixed source and detector work on unseen volumes?

## What is held fixed

The experiment combines three changes with distinct prior predictions. [Round 81](../../round81/transmission/report.md) tested the suppression of freely oscillating modes by a smooth source history. [Round 82](../../round82/shell/report.md) removed the leading periodic image bias with a smooth, finite, signed shell around a positive Gaussian. [Round 83](../../round83/isotropic/report.md) altered the neighbor weights to suppress the leading anisotropic spatial error and tested the improvement with a fourth-order radial derivative.

The [protocol](protocol.md) uses the same tuned time step, the revised spatial rule with q=q*, the same Gaussian positive center and negative shell at radii 28–36, and the same drive schedule on cubes of N=400,550,800,1000,1100 sites per side. N=550 and N=1100 are new volumes for this sequence. The visible spacing is 0.2. The nonlinear update uses reflection symmetry and the counter-independent sector on a periodic cube.

## Prediction for switching

The drive rises for R=8192 ticks and stays constant for another 8192. Its derivative with respect to x=n/R is proportional to sin¹⁰(πx) on the unit interval, with integral one. A smoother rise can reduce the residual excitation of modes whose periods are shorter than the rise. For a sinusoidal power 2p, the normalized cumulative source is

    f(x) = x + Σⱼ₌₁ᵖ (−1)ʲ [C(2p,p−j)/C(2p,p)] sin(2πjx)/(πj),

where C is the binomial coefficient. Using the Fourier transform of this derivative, the predicted residual oscillation amplitude of a harmonic mode at s=ωR, relative to its equilibrium displacement, is

    |sin(s/2)/(s/2)| × Πⱼ₌₁ᵖ |(2πj)²/[(2πj)²−s²]|.

The largest cube contains 7.36 fundamental periods during the rise. Its approximate residual fundamental amplitude for p=5 is 4.20 × 10⁻⁶. Compare 7.37 × 10⁻⁴ for p=1 and 1.96 × 10⁻³ for the original half cosine with the same rise duration. The fundamental alone does not determine a spatial gradient. These estimates motivate the experiment. The direct measurements here are radial gradients and spatial averages.

## Detector

Form the field average on each consecutive group of eight ticks after full switch-on. Measure its negative radial derivative by a fourth-order centered formula along an axis, a face diagonal and a body diagonal. Divide by 1/(4π·1.01·r²) and subtract one. Use all 46 samples at radii 8≤r≤12 and 91 samples at 16≤r<24. The late worst-cycle endpoint is the maximum over 256 cycles in the final 2048 ticks of the spatial RMS at each cycle. The RMS of the late time-averaged profile and the maximum individual absolute error are separate statistics. We also score the worst cycle across all 1024 cycles after the rise. A two-point derivative and a periodic linear susceptibility evaluated on the same volumes provide detector and static controls. No source-sign subtraction, scale fit or clock correction is used.

## Results

Every volume passed both primary thresholds and both late pointwise limits. With p=5 the worst late spatial RMS on any of the five volumes was 0.015968% at 8–12 and 0.001271% at 16–24 with the upper endpoint excluded in the latter band. These bounds also held for the worst cycle over the entire 8192-tick hold. The largest individual late errors were 0.038171% near and 0.002800% far. The two new volumes passed without recalibration.

For comparison, the RMS of the time-averaged profile was at most 0.015968% near and 0.001270% far. The independent periodic linear prediction and measured mean profile differed by less than 0.000025% RMS in both bands. At this level switching noise is much smaller than the fixed spatial error. The simpler two-point detector raised the near worst-cycle RMS to 0.085901% or less and the far result to 0.021141% or less.

The half-cosine control had similar mean errors. Its worst late far RMS was 0.0101–0.0254% across volumes, above the 0.010% threshold on every cube. With p=1 this dropped to 0.00148–0.00177%. With p=5 the late temporal RMS about the mean at 16–24 stayed below 0.00000217%, versus 0.00439–0.01084% for the half cosine. Less fluctuation explains why the measured error of each cycle is so close to the mean error in the p=5 cases.

## What this establishes

A designed signed source on a tuned background can produce a precise inverse-square scalar gradient within a preassigned finite aperture long after waves traverse the periodic box. The coefficients and source history were fixed across these five sizes. This agreement supplies no independent evidence that physical masses create the source, that neutral bodies naturally respond to the gradient or that the same accuracy persists at arbitrarily large radii and times. The largest tested box matters in selecting the rise duration. At fixed duration, sufficiently long waves in a much larger cube lie outside this suppression regime.

## Replay

Run sh replay.sh for the archived analysis. The binaries store one trajectory each for p=5, p=1 and the half cosine (code 0), in that order. A trajectory stores 1024 consecutive eight-tick averages of three rays with 122 samples each. All use binary64. Run sh inverse.sh in a separate copy to regenerate the periodic linear prediction using a C++17 compiler. Run sh launch.sh in a clean copy with no .bin files and SSH access to cloudml GPU 0 to regenerate all nonlinear trajectories.
