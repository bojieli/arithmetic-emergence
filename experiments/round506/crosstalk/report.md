# R506 — Testing direct contamination of the clock readout

The spread of the late carrier slope across five counter shifts is much larger than predicted by adding an undistorted companion tail at the detector. The signal persists if all five clocks are sampled along their mean path. Reversing the companion's internal rotation greatly reduces it. This supports an interaction or scattering explanation. The tests do not establish a unique mechanism or rule out altered propagation into the detector.

At D=220, h=2 dt=.1, t=900…1100, use the five R504 original pairs. Compute the population standard deviation of phase slopes divided by the isolated rest slope, in ppm. Here the observable is the measured rate, before subtracting any gravitational prediction.

| Readout and source | Tracked | Common track | Isolated tail | Static tail | Tracked after reversal |
|---|---:|---:|---:|---:|---:|
| A near B | 12.56 | 12.84 | .0197 | .0212 | .600 |
| C near B | 25.45 | 24.61 | .0250 | .0274 | .586 |
| D near B | 20.28 | 19.71 | .0240 | .0264 | .613 |

For A near B, halving dt gives 13.76, 14.04, .0191 and .0212 for the first four entries. Changing h to 1.5 gives 12.55, 12.83, .0199 and .0212. Reversal acts by counter reflection on the companion. Sampling the local scalar mean at the five moving centers gives RMS phase-dependent variation of 48–61 ppm of vacuum, falling to 1.3–1.7 after reversal. This includes self-field changes. A center position variation of order .01 could also influence the reading. Replacing the individual paths by the common path changes the rate by only 1.18–1.52 ppm RMS for co-rotation.

For the isolated-tail comparison sample B's isolated history at rest-frame distance ργD(t) and time integral of ρ/γ plus ργvD(t), using its mean motion and leading ambient ρ. Use the left-facing tail and multiply by ρ. Generate the five shifts by exact discrete translations. Superpose on the common-track mean carrier, and rerun the phase slope measurement. The static variant uses the native radial profile and carrier frequency at this same event. Both are approximate baselines. No time-dependent dressing, scattered field, applied external field or fitted amplitude is included. Independent of the tail phase convention, its measured maximum relative size is below 2.3×10⁻⁶ during the late window. A bounded phase error of that size gives a least-squares slope error below 3×2.3×10⁻⁶/200 radians per unit time, below .10 ppm of the rest frequency.

Run sh measure.sh with access to cloudml2 and its R504 data. See scores.txt. The earlier part of the tail signal beyond the archived axial aperture is unused in the slope.

## Translation harmonics and onset

Decompose the complex ratio to the five-shift mean at fixed launch position (arrival.py). In AB, the first translation harmonic reaches 100 ppm at t=52, with the same integer threshold at h=1.5 and at dt=.05. The two centers are 220 apart. The initial data already overlap. R510 directly varies that overlap. In spectra.py the dominant slow phase amplitude sits in the first harmonic in the launch translation, although the detector uses the second counter mode. Reversal reduces slow variation while leaving rapid oscillations. See arrival.txt and spectra.txt. This does not measure a superluminal signal.
