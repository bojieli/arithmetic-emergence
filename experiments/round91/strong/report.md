# The strong-amplitude response departs from the weak theory

The [weak-wave calculation](../../round89/normal/report.md) predicts a frequency change gα². The finite packets that showed reduced spreading were launched at amplitudes larger than the minimum background magnitude. An expansion in small amplitude needs a separate test there.

## Experiment

Use the same 400-value periodic plane-wave reduction as round 89. Compare bare linear initial slices with slices containing the predicted second-order corrections at 21 amplitudes between 1 and 160 on both bands. The packet uses q=0.16 and these planes use q=2π/40 to close the spatial cell exactly. The [protocol](protocol.md) fixes a 2048-tick observation time, threshold for a readable coherent mode, and separate estimates of the frequency shift in each half. The two slopes can reveal preparation transients hidden by a whole-interval estimate.

All 84 traces satisfied the specified amplitude, harmonic and phase-step criteria. An observable oscillation can remain readable after its frequency departs substantially from the cubic approximation. A bare upper-band launch of amplitude 30 first crossed the sign of the corresponding checkerboard value at tick 122. All tested bare upper amplitudes of 35 or higher did so by the first update.

## Main finding

For the bare upper carrier, the measured whole-window shift divided by gα² decreased from 1.438 at amplitude 50 to 0.305 at 100. Every sampled amplitude in that interval retained at least 98% of counter variance in the first harmonic. The actual shift peaked within the tested grid at amplitude 60, where it was 0.01004 in angular frequency per unit time. At 100 it was 0.00726, and at 160 it was 0.00325. The normalized ratio decreased monotonically from 50 to 100. The absolute shift did not decrease monotonically.

The shift depends on the observation interval. At amplitude 60 the two half-window estimates were 0.00785 and 0.01196. At 100 they were 0.00723 and 0.00724. The bare upper launch at amplitude one matched the cubic coefficient within 4.34% over the full interval but failed the new consistency criterion on the two halves. In fact no bare launch on either band passed both 10% checks. Correcting the second-order initial data restored agreement on the upper band at 1, 4 and 10. At 100 the corrected initial data produced a whole-window shift of 0.01325, far from the bare result. The second-order expansion is uncontrolled at such amplitudes.

## Implication for a finite packet

At fixed norm a cubic focusing envelope in three spatial dimensions has a limitation. After reversing time if needed, its energy is the positive gradient contribution T minus a quartic contribution P. For a localized profile a and a positive scale s, the normalized rescaling a(x)→s^(3/2)a(sx) leaves the norm unchanged and gives

    E(s)=s²T−s³P.

A stationary profile at s=1 must obey 2T=3P. The second derivative there equals −2T, so it cannot be a constrained local energy minimum in that cubic approximation. This argument concerns the approximate continuum envelope. It does not prove dynamical instability of every exact state of the discrete model.

The finite-amplitude response supplies a reason to examine corrections beyond the cubic theory. Its variation with both preparation and time prevents us from identifying a unique nonlinear potential from the shifts alone. A spatially extended plane test does not demonstrate a stable localized object.

## Replay

Run sh replay.sh for all 84 CPU trajectories with a C++17 compiler. The Python analysis reads only the generated real field projections and compares them with the independently computed weak-wave predictions. The final output records the frequency slopes, first sign inversions, coherence measurements and test verdicts in results.json.
