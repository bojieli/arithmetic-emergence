# R1209 | Can a local force set a working clock in motion?

**Yes for some finite-time tests.** A brief spatial gradient accelerated initially resting packets to about .23c. After the force ceased, a common observer with delayed, finite-aperture measurements read both clocks within 333 ppm on every eligible interval at W=12. A wider packet and another tracking method revealed failures. Here the two harmonics are separate simulations receiving the same force. [R1211](../../round1211/together/report.md) tests two readings in a single interacting field.

## Physical intervention

Start with the stationary [R1203](../../round1203/tilt/report.md) Gaussian, peak .009208151015845567, width W=12 or 24, k1 or k2. There is no phase twist, initial translation, moving target or fitted outgoing profile. Use the [completed lattice](../../round1201/slow/report.md) with c²=B=.95, Ωh=.8, y=p=0 initially, periodic length 768. An external actuator changes local internal bond strength by multiplying U=⟨X²,M X²⟩/8 by a(x,t). For 0≤t≤128 set

    g(x,t)=(x/128) exp(−x²/(2·96²)) sin²(πt/128) χ(x),
    a=1−g   or   a=(1−g/2)².

The taper χ is one through |x|=240 and then drops smoothly to zero at 288. Outside the drive a=1. The actuator respects the internal cycle and acts only where U is nonzero. Both strengths stay positive. This is an external local change to the Hamiltonian with prescribed timing, requiring neither a velocity estimate nor a mass parameter. It is not a self-generated force.

In the homogeneous continuum limit, energy and momentum obey dE/dt=∫aₜU dx and dP/dt=−∫aₓU dx, with P=−∫⟨Xₜ,Xₓ⟩dx. For a weak slowly moving narrow packet, approximate ∫U/E≈1/2, ignore the taper, and integrate the pulse. Then ΔP/E₀≈.25, predicting a free energy-center velocity BP/E near .244c. The two profiles have the same central gradient. Squaring the factor makes the instantaneous small-amplitude mass proportional to 1−g/2. No such mass correction enters the timing test.

At h=1/16 the W12 linear drive gave .22577c and .22832c. Measured work fractions were .02610 and .02711, integrated impulses per initial energy .23768 and .24061. The work identity held within 2×10⁻⁹ of initial energy, momentum within 5.4×10⁻⁶ after dividing by that energy. The moment check uses central differences for field momentum only. At h=1/4 reversing the gradient reversed both speeds to displayed precision and halving strength gave .11537c and .11677c. No-drive records stayed at rest. Fields (`fields.csv`), [protocol](protocol.md).

## What the clocks measure

At each quarter time step interpolate each carrier by eight spatial nodes. Invert its unwrapped phase backward onto the corresponding unforced rest time curve by monotone cubic interpolation. On every common endpoint pair between 128 and 208 spanning ≥32 units of respective polygonal path time τ=Σ√(Δt²−Δx²/B), compare indicated increments with Δτ and with each other. The original test (`pairs.csv`) uses separate center paths, and the [common-path test](common.md) uses one position history for both. No speed fit enters phase calibration or τ. Fitted speeds describe post-drive motion only.

On separate energy centers, W12 linear h=1/16 peak rate errors were −252.31 and −186.82 ppm. The largest signed difference of normalized errors was +74.68 ppm. Without time dilation both clocks missed by at least 25,841 ppm relative to lab elapsed time. However the raw age difference reached −647.40 ppm of mean path time, because the centers moved differently. During acceleration, k1 and k2 lagged their path ages at release by .709 and .715 units. The post-release comparison cancels constant offsets. It cannot establish agreement during forcing. The separate intensity-centroid comparison failed badly for W12, with k1 peak +4426 ppm and post-drive velocity standard deviation .084c.

The shared path below uses the arithmetic midpoint of the two instantaneous energy centers, with bond energy split across endpoints. This requires global simultaneous information. Both phases are evaluated at **the same point on every sampled time slice**. Peak gaps subtract ages before maximizing. Each driven row covers 17,955 pairs. Errors are signed ppm at h=1/16.

| W | Drive | Speed/c | k1 | k2 | Direct gap | Failed pairs |
|---|---|---:|---:|---:|---:|---:|
| 12 | Linear | .22705 | −264.55 | −177.95 | +95.79 | 0 |
| 12 | Squared | .22535 | −102.37 | −59.19 | +47.82 | 0 |
| 24 | Linear | .22220 | −476.02 | +65.62 | +535.81 | 1662 |
| 24 | Squared | .22017 | −203.87 | +45.18 | +245.66 | 0 |

All paths (`common.csv`). The expected general improvement at W24 failed. Even when each individual reading passes, their difference may exceed 500 ppm. Using either energy centroid alone as common path preserved the W12 passes. Tapering the energy centroid about the midpoint over radius 2W reduced the W24 linear gap to +496.69 ppm, changing its pass status. The no-drive midpoint discrepancy was below 5×10⁻⁹ ppm, a calibration identity.

## A delayed receiver

The [supplemental receiver](lag.md) uses only the k1 experiment to steer both readings. From an aperture centered on its own path and tapered from radius 12 to 18, estimate the local energy centroid d and velocity u=BP/E. After 32 time units, update the receiver speed to u+(d+32u−x)/16 clipped to ±.4c. Start at rest. No measured target speed or drive parameters enter feedback. At h≤.25 the distance 18+4h+.4c×32 is below 32c. A two-unit wait covers the phase interpolation stencil plus receiver travel. This assumes a communication channel at speed c and access to local fields, gradients and velocities. It does not implement a material observer.

At W12 and h=1/8, the linear drive gave fitted speed .23322c, peaks +194.75 and +77.52 ppm and direct gap −178.21 ppm. The squared drive gave .23300c, +332.86 and +133.60 ppm with gap −218.40 ppm. All 17,955 pairs passed for each profile. Local energy stayed above .590 of total in radius 24, minimum relative amplitude exceeded .54, measured speeds were timelike, and phase advances were positive and below π. The h=1/4 results also passed. The records (`lag.csv`) apply one observer to two separate packets, without demonstrating that a joint instrument can access both. An initial observer code generator omitted the momentum accumulation. The corrected generator checks that term and the reported observer runs were regenerated.

## Numerical checks and scope

The [solver](drive.cpp) uses a fourth-order symmetric composition of kick and drift with forces at each stage time. Base dt=h/4. On W12 linear energy paths halving dt at h=.25 changed eligible residuals by ≤.031 ppm. Refinement from h=.125 to .0625 changed them by ≤.91 ppm. Doubling calibration and path sampling frequency at h=.125 while keeping endpoint pairs changed errors by ≤.126 ppm, versus up to 12.1 ppm on the fluctuating intensity path. Sensitivity (`sensitivity.csv`). The paired and delayed tests were added after the original separate-path results. Wider force profiles, different instruments and longer times remain open. The drive depends on an externally chosen preferred frame and the value of B enters the interpretation.

Use `bash replay.sh` to rescore, or `bash replay.sh full` to regenerate all CPU trajectories. [Protocol](protocol.md), [mesh extension](extension.md), [common observer](common.py), [lagged observer](lag.py).
