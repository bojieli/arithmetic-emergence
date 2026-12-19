# A wider launch with stronger inward phase curvature passes the 80% aperture test

A single sign-independent preparation passed **80% of launch nonneutral energy and 80% of current nonneutral energy** at every quarter-unit sample through time 256, including the stationary control. The lowest fraction on the fine mesh was **80.586%**, at launch. The two clock readouts at a common detector passed the unchanged [R1231 timing and position tests](../../round1231/combined/protocol.md). The result has a small localization margin and applies to this pulse family and finite observation window.

## Prediction and freeze

[R1231](../../round1231/combined/report.md) reached 78.26% relative to launch during the negative pulse. At the center of that pulse the neutral-subtracted energy falls globally while a substantial fraction of the remaining energy lies outside radius 24. A smaller spatial width at this time helps. A narrower launch alone also increases diffraction at late times.

The [forecast](forecast.py) uses a weak packet with carrier mass m, B=.95 and c=√B. For u=t−x/c and g(u)=½∫(ρ²−1)du integrated from before the pulse, the null coordinate change gives T=t+g and X=x−cg. The transformed center solves X=0. The free paraxial Gaussian with width W and initial phase −κx²/(2W²) has width

    s(T) = W |1 + i(1+iκ) BT/(m W²)|.

For the two projected modes use the sum of m²[(1+ρ²)/2]² exp(−X²/s²)/s. The frequency factor follows from the carrier phase −mT, with kinetic, gradient and mass terms giving a leading density proportional to frequency squared by the local dispersion relation. This approximation ignores envelope derivative energy, the spatial cutoff, self-interactions and detector errors. The inward phase changes the free focus time to mW²κ/[B(1+κ²)].

Optimize the smallest predicted fraction across the stationary case and both known sign profiles, using both launch and current denominators. The [protocol](protocol.md) and freeze (`freeze.sha256`) precede new full evolutions. Numerical quadrature uses 48 nodes per subinterval of the moving domain from −108 to +108 about the predicted center, with boundaries at ±24. Forecast samples concentrate around the pulse and include both observation endpoints. The baseline prediction was .783831. The Gaussian alone reached .809821, above the threshold for omitting the fallback shape term. No global optimality is claimed.

The exact launch parameters are in params.txt (`params.txt`). The protocol prose rounded the width factor down in its last digit. The script uses **1.0378017** times √(256B/m) and **κ=1.3275456** for both modes. This moves the predicted free focus from 128 to 132.51 and reduces the minimum width from .707 to .624 times the original launch width. Keep the original √(12/W) amplitude normalization, A/16 scale and taper. The preparation anticipates the observation schedule and the set of possible pulses. It has no sign information for an individual run.

## Full evolution and independent detector

[launch.py](launch.py) uses the same [25-component evolution](../../round1229/focus/focus.cpp), time step h/4, matched mixed stationary control, and [local sensors](../../round1227/observer/sensors.inc) with the R1231 projectors. It stores nonneutral density separately from total density. The short detector uses both projected local phase gradients and field velocities, a two-unit lag, and the original extrapolation. The analytic center used for design and reference is excluded from steering. [score.py](score.py) replays steering and checks the same phase inversion, reference timing, amplitude, causality and displacement conditions. The interval set contains every sampled pair at least 32 analytic time units apart. The measured reference integrates the 25-label mean along the detector and uses the inverse stationary integral. Pair error compares both indicated time increments with the same reference duration.

| h | Peak scalar | Intervals | Analytic 1 ppm | Analytic 2 ppm | Pair ppm | Measured worst ppm | Launch fraction at 256 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .25 | .8 | 398882 | 21.00 | 26.95 | 10.14 | 21.84 | .84795 |
| .25 | 1.25 | 406444 | 41.72 | 48.83 | 10.39 | 24.52 | .81650 |
| .125 | .8 | 398882 | 12.03 | 21.76 | 10.15 | 22.29 | .84792 |
| .125 | 1.25 | 406444 | 27.08 | 36.87 | 10.04 | 19.72 | .81644 |

Zero violations of the 500 ppm gate. At time 240 both indicated ages were within .001125 of the predicted time offsets −6.051762 and +9.011732 after subtracting laboratory time. The largest absolute displacement error was .02906. The minimum relative projected amplitude exceeded .8338, with phase turns between .0709 and .1285 radians. Minimum spatial communication margin was .7624 and no velocity clipping occurred. The longer-delay phase-only control still missed the negative-pulse timing gate on both meshes. Lag-only and fixed controls exceeded 3000 ppm. See all scores (`scores.csv`), including 200–256 checks and raw scalar without rest calibration.

## Why the minimum changed

The strict radius-24 aperture on the original grid includes sites satisfying |x−detector|<24. At launch it contains .804696 on the coarse grid and .805858 on the fine grid. These are also the minima for both signs and rest on both normalizations. The smallest negative-pulse launch fraction in the interior window 96–168 occurs at 128 on both meshes. At h=.125, .932775 of the instantaneous nonneutral energy remains inside, and the full nonneutral energy is .866723 of its launch value. Their product is .808458, compared with .808474 coarse. The improvement comes from spatial concentration even though the global nonneutral energy dips further. This statistic includes interaction energy and cannot by itself measure radiation or either mode's individual survival. The sampled total energy drift over 0–256 stays below 2×10⁻¹⁰ relative. See diagnostics (`diagnostics.txt`).

The coarse localization margin is only .00470. Grid and aperture endpoint conventions matter at this scale. These samples do not prove a continuum bound or persistence beyond 256. The detector assumes known mode shapes, local field velocity, time sampling, and a matched stationary calibration. No autonomous mechanism selecting the launch or reading the clocks is inferred.

## Replay

Run `sh replay.sh` here to verify frozen inputs and regenerate the scores and diagnostics from the archived records. This passed locally. Run `sh replay.sh full` to recompute the parameter choice and repeat all six evolutions using the repository Python environment with SciPy and NumPy and local clang++. Temporary build files are removed automatically.
