# R707 • Where does the faster mode change?

The shared launch excites both bound modes in a single tangent trajectory. The reversed ordering between ω=.413285 and .41335446 persists at both steps. In [R714](../../round714/matched/report.md) an independent direct measurement of the two amplitudes on a discretely matched carrier confirms this ordering at dt=.05.

|Nominal ω|Continuum pole ratio|Projected forecast .025|Measured .025|Projected forecast .05|Measured .05|
|---|---:|---:|---:|---:|---:|
|.41320446|.852191|.839303|.839240|.824188|.823668|
|.413285|.973651|.959039|.958955|.940692|.940148|
|.41335446|1.104193|1.087724|1.087618|1.065862|1.065291|
|.41350446|1.505480|1.483313|1.483074|1.450450|1.449730|

The ratio is γ₂/γ₁. The primary nominal crossing by linear interpolation in log ratio is **.41330812 at dt=.025**, within .000008 of the [R677](../../round677/crossover/report.md) value .41330030 and inside the .00005 tolerance. The .05 crossing is .41331930. In terms of measured carrier frequencies these are .41330991 and .41332644. The weak Schrödinger–Poisson estimate .41335446 is already on the mode 2 side. At the smaller step and that nominal frequency the massless band supplies 77.1% of mode 2's signed growth, but only .43% of mode 1's.

The discrete projected forecasts (`verify.txt`) give crossings .41330807 and .41331899. The largest observed ratio error relative to these forecasts is .064%. Replacing the measured projection by full-action normalization using the discrete pole factors, extrapolating log ratios linearly in dt² and interpolating by a monotone cubic gives .41330027. Piecewise linear interpolation gives .41329971. The extrapolation shares a model with the pole calculation and cannot independently establish this precision. With the directly measured projection alone the extrapolated cubic crossing is .41330512.

## Calculation

Use the same radial code and geometry as [R703](../../round703/switch/report.md), including the unforced nonlinear 125-field evolution and its tangent. Start the tangent with an equal superposition of weak internal vectors 1 and 2 in j=2, the universal radial bound profile and zero outgoing perturbations. Run h=1 to 500k, sampling every 10. Determine the carrier and both bound frequencies independently by maximizing Hann-weighted central amplitudes within the expected bands. At the output cadence these bands identify the aliases. Simultaneously demodulate both lines with weighted least squares over 100–500k. The two lines are separated by 6.8 to 8.7 cycles over the measurement.

Across r=280 measure the signed radial fourth-order link current F in j=0 and the five lowest j=−1 channels. The estimated growth is −(F₀+F₋₁)/(2S) with S the spatially sampled squared j=2 bound projection times sin[(2ω−Ω)dt]/dt. The discrete follow-up prediction uses [R641](../../round641/native/report.md) at the starting action and explicitly corrects for measuring the projected j=2 action alone. For the same flux this estimates a slightly larger γ than division by full action, especially for mode 1. The step forecast (`step.txt`) was frozen before examining any R707 trace. Applying the same change retrospectively to R703 (`endcheck.txt`) reduces its largest rate discrepancy from 3.28% to .22%.

## Sensitivity to frequency error

With a Hann window of length T, mistuning an isolated monochromatic emitted wave by ΔΩ, holding its bound amplitude fixed, scales the inferred rate by [sinc(y)/(1−y²)]², y=ΔΩT/(2π), with sinc normalized to one at zero and first zero at one. The one-percent tolerance at T=400k is 1.39×10⁻⁶. Shifting both emitted lines by ±2×10⁻⁶ costs about 2.07% of their absolute rates but has little effect on the ratio.

Using continuum Ω without correction even with the observed carrier retains only 57–58% at dt=.025 and about .04–.05% at dt=.05. Applying just the measured mean correction of both frequencies and preserving the continuum splitting restores absolute rates within .023% of the independently demodulated values. Checks with different cuts, windows and assumptions (`sensitivity.txt`) quantify the limitations of locating the crossing by ratios alone.

## What fails for direct amplitude slopes

The exploratory amplitude comparison (`drift.txt`) fails at fixed step on these starts. Even after including the third nearby bound line in a simultaneous fit, the second mode appears to grow faster everywhere. In case b, comparing 100–300k and 300–500k gives 608 and 1229 in units of 10⁻¹² at dt=.05. The discrete pole prediction is 133 and 126. The linear envelope fit (`fit.txt`) retains this problem. A two-step extrapolation of these amplitude slopes gives the correct ordering, with errors up to 3.88%, but is sensitive to the window. Preparing an initially matched carrier in R714 reduces the direct slope errors below .74% for b, c and d without any extrapolation. The signed flux tests and the amplitude tests are consequently distinct. None follows the growth for an entire e-fold.

Use `bash replay.sh` here to verify the saved nominal (`forecast.txt`) and discrete (`step.txt`) checksums and score the stored projections. PREPARE=1 regenerates launch inputs, PILOT=1 runs a CPU smoke test, STATIC=1 regenerates the fixed-action poles. GPU launches used queue.sh and pair.sh. REMOTE=1 repeats remote reduction of the raw traces if still available.
