# R703 • Direct time-domain test of the proposed channel switch

**Both predicted reversals appear in the time-domain radiation.** At ω=.412 the measured signed flux per bound action is 3.26 times larger for mode 1 than for mode 2. At ω=.414 mode 2 wins by a factor of 6.60. In mode 2 the uniform massless contribution rises from 29.0% to 96.1%. Mode 1 remains dominated by the j=−1 wave at both frequencies. These are estimates of linear growth from emitted waves. None of the runs is long enough to observe a full amplitude e-fold.

|ω|Mode|Predicted γ|Measured dt=.05|Measured dt=.025|Massless share at .025|
|---|---:|---:|---:|---:|---:|
|.412|1|2.822×10⁻⁹|2.915×10⁻⁹|2.883×10⁻⁹|.035%|
|.412|2|8.832×10⁻¹⁰|8.883×10⁻¹⁰|8.849×10⁻¹⁰|29.00%|
|.414|1|6.062×10⁻¹²|6.248×10⁻¹²|6.141×10⁻¹²|3.72%|
|.414|2|4.065×10⁻¹¹|4.008×10⁻¹¹|4.051×10⁻¹¹|96.08%|

The registered forecasts (`forecast.txt`) use R666 and R671 outgoing pole rates. The largest relative error of any total is 3.29%, falling to 2.16% at the smaller time step. At dt=.05 the low and high ratios are 3.28 and 6.42. The sign changes agree with [R677](../../round677/crossover/report.md). This two-point test brackets the switch and does not locate it at the precision of the intervening frequency scan.

## What was measured

Construct the real unforced R666 N4 carrier at t=0, truncate its higher-harmonic tail smoothly at r=300…380 and continue its neutral mean with a 1/r exterior. Evolve its nonlinear radial field and an independent tangent field in all 125 internal components. Each tangent starts in j=2 only. Its spatial profile is the universal Schrödinger–Poisson bound wave and the internal vector comes from R671's weak Schur complement. No initial outgoing perturbation is supplied. The tangent equations directly differentiate the site force each step. The launch radius extends to 1400 on h=1 with a cubic damping layer beyond 400 and even outer reflection of the transformed variable. Both fields use fourth-order radial differences and centered leapfrog.

For each trace, search the peaks of the carrier and perturbed bound projections to obtain ω and 2ω−Ω independently of the forecast frequencies. Demodulate the transformed tangent field at temporal frequencies +Ω and +(ω+Ω) after spatial projection into the uniform j=0 and all five light j=−1 eigenvectors. Use a Hann window over 100k…300k, sampled every 10. These frequencies are aliased at that cadence, and the projected sector and prior band identify the representatives. At each radius use the signed current across the radial links crossing the cut, including both first- and second-neighbor links of the fourth-order stencil.

Normalize the current by −2 times the measured bound action in the targeted j=2 orientation, spatially sampled every five sites from radius 3 to 238. The discrete time factor is sin[(2ω−Ω)dt]/dt. The current sum estimates γ via R641's signed-action balance. It omits smaller radiative bands and the action in other harmonics. In the R666 eigenmode for .412 mode 1, j=2 accounts for 98.3% of the action. This omission naturally biases its estimate upward by about 1.7%. The measured fractions are shares of signed action, not energy fractions.

## Controls and replay

Compact scores (`compact.txt`) include both radial cuts, two half-window checks, purity and reflection diagnostics. At the center the target represents over 99.91% of the squared analytic three-mode projections at the selected frequency. Total rates measured at radii 280 and 360 differ by under .002%. The largest discrepancy between a half-window and the full rate is .90%. The incoming-to-outgoing amplitude estimate is under .031% after allowing for the local 1/r mass shift. The simpler vacuum comparison in results.txt (`results.txt`) gives up to 1.59%. That comparison overstates reflection because it uses a vacuum wavenumber inside the neutral tail. The shift correction affects the reflection diagnostic only.

Use `bash replay.sh` to verify the forecast checksum, test synthetic waves and rescore the saved compact projections. PREPARE=1 regenerates launch inputs. PILOT=1 builds the CPU form of run.cu and evolves a short pilot. The four GPU pairs were launched via dispatch.sh and pair.sh. The GPU code writes 48 MB per trace. remote_score.sh and fetch.sh use mier-connect ssh to reduce each remote trace and retrieve the complex projections. The local .npz files retain all 100 projected signals at the three frequencies in five windows. Repeating frequency searches requires the original raw traces. The GPU run covers 6 million and 12 million steps per pair member, for a total of 72 million radial steps.
