# A moving clock must be read on the measured trajectory

The earlier sign reversal in the second clock was an artifact of comparing different paths. The [previous check](../clockscore/report.md) changed the trajectory in the proper-time integral while reusing phase readings from the original trajectory. That experiment measured sensitivity to a mismatched reference. It did not remeasure a clock on the new path.

## What changed

On each time slice we read the phase in identical Gaussian windows about three positions. X tracks the carrier contribution A. Z tracks A + 2B, including its second harmonic. Y tracks the first moment of the recorded energy density. The original run only read the phase around X. We reran both species at 120% amplitude, with the same lattice, time steps, boundary, profiles, gradients and launch parameters. The original 82 recorded columns were exactly reproduced on all four moving trajectories. The additional readouts do not modify the dynamics.

For trajectory W, define τ_W as the cumulative sum of √(1−ΔW²) using unit sampling after a 31-point quadratic smoothing of W. Let L denote the fitted slope over times 210 through 420 and φ_W the unwrapped phase at W. Use the stationary phase function b_W measured with the same centering method. The residual in moving-to-rest ratio is

    R(W) = [L(φ_W) − L(b_W ∘ τ_W)] / L(b_W).

For local phase ωt−kx, moving the window from X to Y changes the phase by k(X−Y). At constant speed v the predicted phase changes to first order by Ωγv(X−Y), with Ω the rest rate. Hence k close to Ωγv can give nearly unchanged residuals even when the inferred speeds differ. No such equality enters the measurements. Using the launch k overestimates the measured primary shift. The primary observed shift was about 70% to 85% of this estimate across the eight comparisons. Several missed the ±20% sensitivity interval. The phase of a finite window also depends on the spatial envelope.

## Main results

All numbers below are differences in percentage points. The first number is R(X), the second keeps the phase on X while predicting elapsed time on Y, the third is R(Y) and the fourth R(Z).

* First clock, speed .22, +0.256, +0.225, +0.251, +0.253.
* First clock, speed .31, +0.292, +0.205, +0.284, +0.284.
* Second clock, speed .22, +0.069, −0.068, +0.049, +0.050.
* Second clock, speed .31, +0.465, −0.240, +0.378, +0.383.

All eight paired comparisons retained the original sign and cut the change relative to the original residual by more than half compared with holding phase fixed. The two speed labels describe the carrier. The energy velocities were different. The second species failed stationary carrier retention, and at .22 also failed moving retention. Its measurement discrepancy is informative about the readout but cannot serve as a comparison of two durable clocks.

## Why the paths diverge

Writing X_B for the second harmonic center, X−Z = 2B/(A+2B) (`X−X_B`). Decompose each product increment with midpoint weights, then fit slopes of the cumulative contributions. This is an exact identity. For the second clock near .31, the .022458 gap in X and Y speeds consists of +.022161 from relative displacement of the harmonics, −.002621 from changing weights and +.002918 from the remaining Z versus Y difference. The latter includes the way energy is assigned locally. A forward lattice gradient stores a link contribution on one endpoint, so the energy center can have a small initial offset. The spatial gradient diagnostic keeps absolute initial phase differences for that reason. The decomposition is descriptive. It cannot establish the microscopic cause of the transfer.

## Reproduction

Run bash reproduce.sh to reanalyze archived trajectories on cloudml. The original and extended measurements use phase columns 69, 86 and 103, counting time as column zero. Adjacent pairs offset by two and four provide demodulated and point measurements. The simultaneous phase gradient diagnostic is exploratory because all three paths and windows overlap. The measured phase is sensitive to the window. No unique clock velocity follows from these observations.

## Standard versus strong preparation

Both standard movers and both stationary controls pass the original compactness checks at carrier speed .31. The standard species rates differ by .000819, meeting the original .001 criterion. Their history residuals differ by .001363 on the carrier path. The comparison changes under the choice of readout. Across three centers, three readouts and three smoothing lengths, 19 of 27 absolute differences exceeded .001, ranging from .000895 to .001462 overall.

For the first species alone both launch amplitudes also pass the original compactness checks. The raw moving-to-rest ratios differ by .001188. After transporting each resting phase history, the difference in residuals is .002307 on the carrier, .002281 on the energy path and .002266 on the combined path. Across all 27 choices, the range was .002264 to .002638. These are correlated diagnostics, not independent replications. The runs match carrier velocity, and the other centers are measured on the same trajectories with no independent velocity rematching. The initial packets are evolving and coupled to a background field. These results establish preparation sensitivity over the chosen time window.

Use standardscore.py with the archived data directory as both arguments on cloudml. See contrasts.txt.
