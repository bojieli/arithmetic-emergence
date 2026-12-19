# R517 | What free-fall clock rates identify

**The timing curves strongly favor a kinetic correction given an independently specified scalar field and trajectory model. The curves alone do not identify separate clock speeds or establish a unique coupling.** A single common law transfers reasonably across all four profiles. There are systematic B-dependent residuals. Their interpretation as distinct fundamental speeds is unstable under phase, separation, window and trajectory treatment.

## Measurement and assumptions

These are R496, R502, R504 and R509 classical orig pairs in the 25-component axial sector. No new simulation. Use counter-2 phase rate relative to the isolated clock in ppm. The baseline prediction uses scalar monopoles from isolated profiles and measured centroid worldlines. This is **additional** information beyond timing. Below I also remove the worldline input. Profile labels A,B,C,D refer to different preparations of the same field family.

Fit equally weighted receiver rates for ordinary aligned D=220 at h=2, aperture 40 in disjoint windows 450–600,700–900,900–1100. The endpoint at 900 is shared. Count mixed directions once each, identical pairs left only. This yields 48 rates from ten pair trajectories. No claimed independence between windows, receivers or replicated configurations. The holdouts are retrospective, with older reports already available. R504 supplies nonzero counter shifts and reversed launches, R496/502 aligned D=260, R509 full-orbit phase tests at 260 and 300. These tests overlap in some runs and must not be pooled as separate evidence.

Let G be the slope contribution of the negative retarded scalar S and K the slope contribution of (1−S)(√(1−v²)−1) at c=1. Fit measured y≈gG+bK. A common coefficient b approximates 1/c² in a weak-velocity expansion if the scalar propagation speed is independently fixed and cross terms are negligible. Neither g nor b fitted this way recomputes the motion. For each model the table reports RMS ppm. The D300 column averages over all five translations first.

| Model at dt=.1 | Train | D220 nonzero shifts | D220 reversed | D260 aligned | D300 phase means |
|---|---:|---:|---:|---:|---:|
| Fixed g=b=1 | 17.77 | 14.72 | 7.50 | 5.07 | 1.45 |
| Separate scalar per receiver, b=0 | 174.27 | 158.72 | 155.78 | 152.82 | 149.67 |
| Fitted common g,b | 16.25 | 17.73 | 10.46 | 6.84 | 6.42 |
| Separate g, b=1 | 15.78 | 14.62 | 4.01 | 4.86 | 3.11 |
| Separate b, g=1 | 16.67 | 13.47 | 3.28 | 4.24 | 1.95 |
| Separate g,b | 15.04 | 15.40 | 4.49 | 7.01 | 3.88 |

The reversal and phase columns cover AA, AB/BA, CB/BC, DB/BD. The D260 aligned sample covers all four clocks. R509 phase means use AB/BA and CB/BC. The fixed prediction performs best at D300, though a receiver-dependent kinetic coefficient improves some nearer cases. A scalar-only alternative with separate constant receiver couplings misses all tests badly. This rejects that specific restricted alternative.

## Degeneracy and numerical controls

* At dt=.05 the aligned D220 all-window fit gives g=1.001820 and b=.972666. The normalized column inner product is .901 and the unscaled condition number 40.9. A scalar shift Δg=.001 can be partly absorbed by Δb=−.01594. Restricting to 900–1100 raises the inner product to .990 and condition number to 90.3. The fit then gives g=1.010354, b=.869252. Late-only receiver-dependent fits reduce D220 training RMS to 5.59 ppm from fixed 14.95, but at D260 aligned give 21.51 versus fixed 3.29 ppm. At dt=.05 that D260 comparison contains A and B only.
* At dt=.05, fitting the two AB directions separately by phase preparation gives common b across receivers ranging .92142–1.01493. The same five-shift orbit averaged before fitting gives b=.96977 at D220, .98162 at D260 and .99074 at D300. When fitting both parameters per receiver to the D220 means, RMS is .677 ppm in training and 2.433 ppm on D300 means, where g=b=1 gives .682. The apparent flexibility does not transfer reliably.
* Changing dt=.1 to .05 shifts the fixed-law D220 residuals by 2.66 ppm RMS, max 4.15, and the fitted common b by −.00198. The .2 to .1 shift was 11.09 ppm RMS. The corresponding h=2 to 1.5 shift at dt=.1 is .120 ppm RMS, max .280. Apertures 30 and 50 change residuals by .251 and .096 ppm RMS. Second-order time extrapolation using .1 and .05 yields g=1.001740,b=.972005. It cannot remove preparation or finite-source systematics.
* Excluding every pair with broad B at dt=.05 gives g=1.000024,b=1.001655. Thus the apparent offset far exceeds the fitted timestep change, but depends strongly on profile inclusion.

### Refit a speed rather than its leading coefficient

Using compact trajectories, solve R=|x(t)−y(t−R/c)| and set S=q_source √[(1+u/c)/(1−u/c)]/R, where u is the retarded partner speed toward the receiver. Compute slopes of the integral of (1−gS)√(1−v²/c²)−1. Profile g analytically at each c then minimize residual RMS for .8≤c≤1.25. At unity this reproduces the archived prediction within .000016 ppm. Positions, velocities and charges remain external inputs. Even a true speed change would also affect dynamics, which this conditional fit does not implement.

| D220 selection | c at dt=.1 | c at dt=.05 | g at dt=.05 | D260 RMS at dt=.1 |
|---|---:|---:|---:|---:|
| All | 1.01377 | 1.01476 | 1.001795 | 6.90 ppm |
| No B | .99839 | .99918 | 1.000031 | 1.19 ppm |
| Late only | 1.07526 | 1.07667 | 1.010323 | 27.60 ppm |

These systematic shifts are much larger than the matched timestep changes. The numbers do not measure species-dependent limiting speeds. A direct wavefront measurement or independently prepared velocities would be needed for that interpretation.

## Removing the measured trajectories

Assume calibrated initial separation D, known source charges q from isolated monopoles, and an independently chosen inverse-square fall from rest. For M=q_r+q_s, integrate r''=−M/r² using r=D cos²θ and θ+sin θ cos θ=t√(2M/D³). Assign displacement of receiver q_s(D−r)/M, compute the retarded field and kinetic contributions as above. Use only archived timing slopes as the measured dynamic inputs. At dt=.1 the fitted common b is **1.0170**, versus **.9746** on measured tracks. Aligned D260 fixed-law error is 9.16 ppm compared with 156.20 ppm for a scalar-only per-receiver fit. The kinetic indication survives this specified approximation. Truncating the trajectory to initial constant acceleration, with leading retardation, instead gives b=1.8903 and D260 fixed-law error 63.73 ppm. That truncation is inadequate at this infall fraction. Its bias demonstrates how the orbit prior affects identification.

With no worldline information or dynamical assumption at all, the ambiguity is exact. A normalized timing rate r(t)=(1−gS(t))√(1−v(t)²/c²) permits S(t)=[1−r(t)/√(1−v(t)²/c²)]/g for any admissible chosen speed and trajectory. Calibrating neither tail strength nor coupling introduces a further exact rescaling g→λg, q_s→q_s/λ at fixed trajectory. Fixed separation data and a dynamical force law can break these degeneracies only by supplying extra information. The present results support common kinematics as a predictive approximation under those inputs.

## Replay

Run `sh run.sh` with NumPy and SciPy. score.txt contains every holdout model and coefficient, controls.txt matched sensitivities, orbit.txt alternatives without measured tracks, speed.txt joint-speed fits. Unused C,D entries are zero placeholders in the AB-only block. The raw archives stay in their original round directories. No GPU was used.
