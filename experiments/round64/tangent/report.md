# Can the local wave equation predict the full clock signal?

**Yes for the tested weak signals, given detailed initial data.** One spatial perturbation forecast per launch and write event predicted four phase choices and both evolving rates throughout all 18 settings. A simpler speed-based reference passed the mean-rate test in 16 settings and the local-rate test in none.

![Prediction errors for the tag on every speed, direction and write time](forecast.png)

## The question behind the experiment

In the [preceding experiment](../../round63/clock/report.md) a reference computed from measured speed and a stationary oscillator recovered a binary sign. It often missed the absolute angle, and the tag rate varied within each run. The eight written phases retained approximately the same angular separations. This suggested testing whether a **single spatial response** could predict how all the phases evolve.

At each point the graph carries five real field values. An equal field on those five copies is neutral. A small sinusoidal variation across them carries a complex phase. The writer prepares a separate moving pilot, takes half of its second harmonic within a sphere of radius eight, rotates it, and writes it into the moving neutral wave on two consecutive time slices. The original nonlinear wave rule then propagates that signal for 120 time units.

The new forecast evolves the neutral packet and the derivative of the field equation about that packet. The derivative tells us how a small disturbance propagates through the entire moving field. In the linearized dynamics the second harmonic evolves independently and a rotation of its input rotates every subsequent output by the same angle. This lets the receiver forecast one complex reference for every possible angle. Finite-amplitude propagation in the original nonlinear dynamics can violate that prediction.

## What the receiver knew

The spatial forecast knew the full microscopic launch, including the imposed boost and phase. It also knew when, where and how the write would occur. It independently propagated the associated positive perturbation, truncated and halved it at writing, and made one forecast per setting. The scalar comparator used measured prewrite speed from the neutral history, a stationary reference and a lattice correction. Both receivers knew where to look. Neither used a fitted phase or any measured tag from the new pilot or target.

We froze all forecasts before acquiring the nonlinear targets. The SHA-256 of the forecast manifest (`freeze.sha256`) was `ee5dfdcb0cf4c250a46e11d5b25d9af08c0d8f9a339aaa59d259d6ecbf2f292d`. This is an internal record. The [protocol](protocol.md) and [methods](methods.md) give the exact tests and equations.

The held-out launch speeds were 0.21, 0.32 and 0.44 along W, X and their equal diagonal. Writes occurred 34 or 50 time units from launch. For each of these 18 settings we tested four angles, 45°, 90°, 225° and 270°, against an eight-class decoder. Only four classes were written. A setting passes a criterion only if every tested angle passes it.

## Results

**Reading the angle.** The spatial model made zero errors in 43,272 decisions across 72 trajectories and 601 sampled times each. Its largest angular error was 0.0190 rad or about 1.1°. Every trace passed the fine phase criteria of RMS below 0.10 rad and peak below 0.20 rad. The scalar model made 407 wrong decisions, with 6/18 perfect settings and 0/18 fine phase successes. Its peak error was 0.8831 rad. Restricting the scalar test to +96 through +120 raised the corresponding counts to 11/18 and 1/18.

**Tracking clock rates.** Align each phase only at writing, then test its accumulated change over the full interval. The spatial model missed the tag by at most 0.0231 rad and the carrier by less than 0.000024 rad. Its largest tag rate discrepancy was below 0.00105% on a full-period fit and 0.0265% on any 20-unit fit. The corresponding carrier errors were below 0.000008% and 0.000036%. All 18 settings passed the local 0.1% criterion at both write times and every speed and direction. The scalar reference missed the accumulated tag phase by up to 0.988 rad. Its worst short-window discrepancy was 1.462% and every setting had some window exceeding the tolerance. This compares predicted and observed **varying** rates, so it allows the clock to speed up and slow down.

**Finite-amplitude corrections remain.** A supplementary calculation compared the actual complex responses after removing the known input rotations. Opposite pairs differed by up to 0.314% of predicted RMS magnitude. The largest complex deviation from the forecast was 1.571% on that scale. The probability of success on unrelated signals cannot be inferred from these correlated, deterministic trajectories.

## What the improvement costs

One forecast evolves two three-dimensional fields of 187.5 million real values for 770 or 850 updates each. That requires about 289–319 billion site updates, excluding center tracking and setup, and about 10.81 GB of allocated device memory. Median elapsed time per setting on the shared remote GPU was 13.71 seconds including SSH, compilation and data transfer. The scalar calculation takes two 901-step oscillator sequences shared by all settings, plus dispersion calculations, interpolation and access to a measured neutral center. The spatial comparison changes both the computation and the launch information available. Their separate contributions remain unresolved.

## What this establishes

The experiment can test whether one response to an independently known weak input predicts several written angles. The linearized equation has a continuous phase symmetry inside one internal harmonic even though the underlying graph has only five cyclic shifts. The symmetry follows from a neutral background and a derivative that is the same on every copy. The approximation at finite amplitude is a measurable dynamical question.

A spatial calculation also follows local waveform distortion. Its success leaves a separate physical question unanswered. Can two independent clocks be described by one time transformation inferred from motion alone? The present forecast uses microscopic initial data, a boost built into the preparation, a known lattice time and the full dynamical law. It provides no independent measurement of a universal proper time or a reason that spacetime must emerge from computation.

[Replay the experiment and independent checks](replay.md)
