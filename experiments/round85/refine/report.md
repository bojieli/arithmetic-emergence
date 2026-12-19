# The resonance moves when the time step changes

At period 3680 the very large gain in [the original study](../../round82/resonance/report.md) depends on the discrete carrier. Retuning its half-period from four ticks to eight suppresses the amplification at this wavelength while producing a narrow resonance at a different wavelength. We test infinitesimal sine perturbations of the actual unforced nonlinear background. The reference lattice and spatial coefficients stay fixed. This is not an extrapolation of the finite-amplitude saturation dynamics.

## Tuning and calculation

For each even number m of ticks per half-orbit we use two initial samples of equal amplitude. Write T for the half-orbit duration, h=T/m, C=15 and b=1+C−0.2 log A. Starting with y at one on both slices, advance with acceleration y(0.2 log|y|−b). The amplitude is U=Ay. A uniform perturbation x starting at one advances with acceleration x(0.2 log|y|−b+C+0.2). Solve two equations by varying T and b. The two samples of y around the quarter-orbit crossing must have opposite values. The corresponding samples of x must agree. Reflection then supplies the full orbit and a periodic zero mode. The sampled carrier avoids the exact zero. This procedure changes the launch peak and step together and retains the critical response at each resolution.

Apply the [eight-tick calculation](../../round82/resonance/report.md) with the block replaced by 2m samples. Each row uses the new orbit's own eight predicted growth times as well as a common duration equal to 2,327,120 original ticks, rounded to a full orbit. The two amplitude errors are ±3 parts per million relative to that orbit. The forecast uses the unperturbed transfer and its first variation. The check evolves the carrier and the linear spatial tangent at every tick without resetting either.

## Results

At m=4,8,16,32,64 the predicted nearest periods divisible by ten were 3680, 5700, 8250, 11730 and 16610. At these periods, the peak sine displacement gain exceeded 1100 for both signs over eight predicted growth times. The discrepancy in log optimal gain from the first-order forecast stayed below 0.018. The same duration test at period 3680 after refinement gave peak displacement below 1.013 at all four finer resolutions. This also held for the common physical duration at period 3680.

At m=128 and 256 the predicted centers shift to 23500 and 33230. We did not run long trajectories at these settings. The ratio of predicted band half-width to central frequency rises from 0.0020 at m=4 to 0.166 at m=256. The small-detuning expansion is not uniform in m. A trend in the resonant wavelength cannot establish the continuous limit at fixed detuning. See the independent [continuous calculation](../continuous/report.md).

## Numerical checks

The largest shooting residual was below 3 × 10⁻¹³. At fixed supplied double-precision parameters we repeated the carrier and tangent calculation on x86 with a 64-bit significand using long double. Across the 36 records the largest relative peak difference was 0.00128% and largest absolute log-gain difference 0.00001284. The local arm64 platform aliases long double to double. This check bounds observed variation across implementations and does not give a rigorous error bound. The orbit parameters themselves were computed in double precision.

Run python3 run.py and python3 check.py. The comparison uses archived wide.txt and requests.txt. The optional audit.sh regenerates those measurements with the same input on the configured x86 cloud host. See the [protocol](protocol.md).
