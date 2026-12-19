# R1124 · A different massive harmonic carries a moving clock

**The second harmonic passes the timing, localization and chirality tests.** At speed .3 the axial preparation retained 81.36% of launch energy within radius 100. Its largest inverse timing error was 18.79 ppm over all sampled intervals of nominal proper duration at least 1,000. The corresponding resting reference retained 81.24%. Both passed 21 of 21 late current observations.

## What changed

The [registered test](protocol.md) uses the same isolated geometry as [R1123](../../round1123/timestep/report.md) and the same positive graph as [R1101](../../round1101/memory/report.md). Switch the launch harmonic from y index one to two, add a fixed phase π/7 and set W=70/φ, with φ the golden ratio. Its graph mass is φ times the original, so mW is unchanged. Peak amplitude remains .009208151015845567. The moving axial width is W/γ and the velocity uses the derivative of that narrower envelope. The receiver reads the second Fourier coefficient at transverse radius ten and z=vt. The interacting evolution retains all five fields. The graph is unchanged by translations, but multiplying the labels by two does not preserve its edges.

This comparison simultaneously changes width, phase, mass, launch energy and the number of cycles observed. The [equal-width intervention](../../round1128/width/protocol.md) provides a control. The x-invariant continuum subspace and axial symmetry remain imposed.

## Timing

The inverse receiver maps the moving phase to measured rest time by monotone cubic Hermite interpolation and compares elapsed age with Δt/γ. All integer endpoint pairs in 2,000…8,000 with at least 1,000 nominal proper units are included. Lab slopes are fitted on equal lab intervals. Age matching instead samples rest phase at t/γ. The fine step was primary. A matched coarse rest cylinder was added to the initial moving coarse control.

| Time step | Lab slope ppm | Age slope ppm | Whole inverse ppm | Signed worst ppm | Worst interval |
|---|---:|---:|---:|---:|---|
| .1 | +17.563 | +32.547 | +33.563 | +51.687 | 4,383–5,861 |
| .05 | −8.295 | +6.251 | +7.031 | +18.793 | 4,333–5,382 |
| Extrapolated phases | −16.915 | −2.516 | −1.826 | −14.385 | 4,591–5,640 |

The fine maximum clears the 500 ppm target and the stricter 150 ppm forecast. None of the 12,263,628 tested intervals exceed either. Requiring at least 3,000 units gives a 10.67 ppm maximum. The largest change in individual interval errors from dt=.1 to .05 was 34.90 ppm. The extrapolation assumes quadratic time error and changes the sign of the largest error. A [third step](../../round1136/convergence/protocol.md) will test that assumption.

An independent spherical CPU rest integration at dt=.1 differs from the coarse cylindrical reference by −.0343 ppm in fitted phase slope. Using the CPU rest reference gives a worst error of 51.72 ppm. The early CPU normalization script initially used half the specified width in the current denominator. Correcting the denominator left the read count unchanged. The main cylindrical measurements used the specified width throughout. See [radial notes](radial.md).

## Field checks

Using radius 100/φ instead of 100 retains 78.18% at rest and 78.22% in motion. The late current medians are 12.24 and 12.04 times the rest launch current. The minimum detector magnitude over the timing interval exceeds 2.16 times its launch value. Maximum phase steps are below .675 radians at unit cadence. The median late ratio of the first to second harmonic magnitudes is .00535 at rest and .00516 in motion. Nonlinear generation of the lighter harmonic remains small at these probes. Pointwise amplitude cannot determine the total emitted energy.

Both launch energies agree with direct Gaussian integration within 45 ppm. The moving launch has total energy 9.0703, compared with 8.6528 at rest. These results support finite-time transfer to a different graph mass under a particular preparation and detector. They leave persistence at arbitrary times, perturbations outside the subspace and microscopic realizability open.

## Reproduction

Run bash replay.sh here with NumPy and SciPy to score the compact files (`compact`). Rebuilding the radial checks uses bash radial.sh followed by radial_score.py. For new GPU data compile overtone.cu with nvcc -arch=sm_90 -std=c++17 -O3. Run arguments from column three onward in plan and extra, save stdout to the tag in column two followed by .bin, and run reduce.py, centroid.py and aperture.py with plan and extra as arguments in a fresh directory. The [R1109 Fourier format](../../round1109/isolation/methods.md) is unchanged. The detector's dominant component is now in columns 6–9 of the full modes arrays. The five-field nominal record alone omits this carrier.

Measured values (`results.log`) · [Source](overtone.cu) · Radial reference (`radial.log`)
