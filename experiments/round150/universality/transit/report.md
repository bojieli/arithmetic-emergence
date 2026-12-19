# A neutral wave crosses a charged emitter with a measurable excess time

**All three fitted arrival shifts were positive and within 5.6% of a precomputed delay.** Turning off the sender exposed a separate limitation. The charged source by itself tripped the fixed half-height threshold at all three distances. The shifts are measurable in controlled differences of simulated records. A bare amplitude detector cannot attribute them to the sender.

## Measurement

Launch a neutral plane pulse in a freely evolving R150 source at t=40 and compare the mean neutral displacement in a disk across the source with the vacuum pulse. Both launch slices include the same added perturbation and there is no later drive. Divide the trace by the known four-step soft-mode profile. Subtract opposite pulse signs to isolate the odd signal. Project its difference from the vacuum trace onto the negative time derivative of the reference after removing the component parallel to its amplitude. This estimates displacement in time. It assumes a small deformation of a known pulse. Each tick is .2, roughly forty thousand times the fitted displacement. This is a numerical interpolation, not a tick-count measurement. The neutral mode is scalar.

## Forecasts and measured delays

The line-integral forecast uses the previously calculated emitter strength and a Gaussian retarded field. No arrival data enter its calculation. The following values are in units of 10⁻⁶ of simulation time.

* Separation 32 gave 4.511 fitted and 4.425 peak, against 4.378 predicted. Fixed and own half-height crossings gave 3.377 and 4.073.
* Separation 40 gave 4.954 fitted and 5.049 peak, against 5.096 predicted. Fixed and own half-height crossings gave 4.135 and 4.828.
* Separation 48 gave 5.379 fitted and 5.408 peak, against 5.693 predicted. Fixed and own half-height crossings gave 4.672 and 5.416.

The primary peak and fitted estimates agree within 2%. The measured amplitude also shifts. A fixed threshold is sensitive to that change. Positive-pulse minus no-pulse yielded approximately 4.49, 4.94 and 5.37. Each sender-absent source exceeded the fixed threshold, reaching .546, .465 and .435 of the launch amplitude at the three distances. A vacuum pulse peaks near half the launch amplitude.

The strict lower bounds on sender dependence were updates 9, 12 and 14. The first signal exceeding 10⁻¹² of launch amplitude arrived at 62, 93 and 126. The maximum pre-bound normalized value across all conditions was below 4×10⁻⁷⁴. A detected onset depends on threshold. None of these measurements identifies the peak with the earliest causal influence.

## Controls

* Increasing N600 to N800 at fixed spacing changed the primary fit by .00664%. The largest absolute free peak discrepancy against the one-dimensional recurrence was below 2.63×10⁻¹².
* Reversing γ and halving the sender amplitude changed the fit by less than 6×10⁻⁸ fractionally. At γ=0 the residual was 2.78×10⁻⁹ of the strong response. Reducing γ from .032 to .001 gave the predicted factor 1/1024 within .00052% relative. Halving source amplitude gave one quarter within .46%.
* Keeping only the neutral background at launch yielded 1.734 fitted. Keeping only the charged field gave 3.227. The charged wave regenerates the neutral field after the intervention. This decomposition by initial conditions does not isolate microscopic propagation and scattering mechanisms.
* Uniform biases ±.0001 yielded opposite fitted delays of magnitude 4.242, and peak shifts of magnitude 4.232. The advance and retardation both pass the original 5% test using the smooth approximations 4.366 and 4.405. After the run, including the two filters P=1−L/C in the one-dimensional linearization L−2γb PDP predicted 4.241821 and 4.232238 for positive bias. The input filter acts on the neutral link differences and the output filter acts on their divergence. The original tests and forecasts remain unchanged.

## Interpretation and replay

The scalar coupling changes both the propagation speed in a uniform control and the shape of the signal moving through matter. The line integral is an approximation. The R186/metric calculation predicts that the direct uniform long-wave speed shift falls quadratically in lattice spacing. The 3D experiment uses one spacing, so a nonvanishing continuum delay remains unestablished.

Run `sh replay.sh` here to repeat the original scoring and `python3 portable.py` for a temporary score-only replay including the later filter calculation. Portable use requires portable.sha256 and each path it lists relative to the repository root. Raw CUDA reacquisition in a separate copy uses `sh launch.sh KEY` for each key in config.py on GPU 2.
