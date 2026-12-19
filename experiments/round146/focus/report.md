# Independent launch phases can focus a free clock in three dimensions

**At time 30 a ball of radius four held over 63% of the wave intensity and 62% of its signed charge.** A receiver moving at constant velocity read a monotonic clock phase whose calibrated age agreed with its predicted elapsed time within 1%. This held in twelve tests combining four small wave numbers with three choices of box and bandwidth. Higher wave numbers failed the timing test. The effect is a deliberately timed focus in the free law, with no demonstrated binding or arithmetic readout.

## Why the previous launch spreads

[R144](../../round144/dimension/report.md) found that extending the original axial clock over a finite transverse area could preserve its local phase while leaving little intensity near the receiver. Simply adding a quadratic phase in each transverse direction did not fix this. In a nine-case screen with the original axial profile, the best case put about 31% of projected intensity in the ball.

Bandwidth supplies a necessary condition. For period 120, the receiver ball includes 685,793 samples on the projected tile grid out of 960² × 4,800. In a subspace of D Fourier modes, Cauchy bounds the fraction in this ball by D times that sample fraction. Retaining only harmonics −6 to 6 on each axis means D=13³ and at most 34.1% concentration for **any phases**. The original moving axial displacement had 96.3% of its own power in those 13 axial harmonics. That axial percentage alone does not prove an impossibility in three dimensions.

## How the new launch is prepared

Let p run through the allowed wave numbers on one axis. On that axis choose the complex Fourier amplitudes

    f(p; k) = exp[−(p−k)²/(4s²)] exp[i T √(μ²+c²p²)].

Use T=30, s=.40, μ=.75 and c≈1.099509. The two transverse factors have k=0. Multiply them by an axial factor with the stated k and by the axial translation phase described in [methods](methods.md). The cell profile is the original charged clock pattern. Set the initial canonical momentum everywhere to −.90i times the displacement in the complex harmonic convention. The real field includes the conjugate harmonic.

This preparation factors into three one-dimensional envelopes and a known cell pattern. It requires neither a joint propagation history nor a momentum-dependent choice of polarization. The parameter μ is a launch setting selected in a preliminary screen. It differs from the free rest frequency .5373. The separate phases approximately compensate the spread in arrival times. Exact dispersion depends on the sum of squared momenta inside a single square root, so a residual error remains.

## The relationship between clock and observer

The original path used the group speed of the central wave number. For a broad spectrum that estimate can place the receiver far from the packet. At k=.20 its nominal endpoint was zero while the circular projected charge center reached −3.27. The nominal receiver then captured at most 42.3% of intensity and had 3.41% timing error. Measuring along the global charge center instead gave at least 66.4% intensity and .60% timing error. That center would require access to distant measurements.

A predictive receiver avoids this dependence. Calculate the initial center from the imposed spectral phase and launch weights. Move at the estimated initial charge current divided by charge density, v₀=c²k/.90. The receiver needs the launch parameters and a rest calibration. It takes no steering input from the simulated field.

The following results use period 120 and harmonics −24 to 24. The two enclosure columns are lower bounds for the complete physical ball, evaluated numerically. The age error is the maximum absolute difference across all .1-spaced observations divided by predicted final elapsed time.

| Axial k | Speed / c | Intensity | Signed charge | Age error |
|---:|---:|---:|---:|---:|
| .05 | .061 | .678 | .684 | .268% |
| .10 | .122 | .671 | .674 | .233% |
| .15 | .183 | .659 | .656 | .423% |
| .20 | .244 | .639 | .628 | .919% |
| .25 | .305 | .609 | .589 | 1.337% |
| .30 | .367 | .566 | .535 | 1.868% |
| .35 | .428 | .503 | .462 | 2.924% |

Across k=.05 through .20, increasing the Fourier cutoff by 50% or increasing the period by 50% at fixed cutoff preserved both tests. The error at k=.20 ranged from .771% to .919%. At k=.35 the charge lower bound alone cannot resolve half enclosure. Timing clearly fails.

## What this establishes

A finite three-dimensional free clock can concentrate at a planned event using independent launch envelopes. A receiver with a specified trajectory can obtain an approximately relativistic age over this range. We selected the preparation and then the receiver after examining earlier results. The high-speed extension was the independent challenge to that receiver. These observations give no general equivalence between the clock phase and proper time.

The remaining question is whether the same prepared clock can accept two independently launched operands and retain their product under full three-dimensional dynamics. Test this with a fixed finite-band launch, blanks, reversed twists and unsynchronized arrival offsets. Keep the sphere and trajectory criteria fixed. Vary the readout time independently of the designed focus to distinguish persistence from transient concentration.

[Protocol](protocol.md) · [Detailed methods](methods.md) · Prediction results (`predict.txt`) · [Replay](replay.sh)
