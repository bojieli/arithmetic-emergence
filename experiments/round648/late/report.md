# R648 — Can trapped W modes explain the late growth?

**A nearly resonant W mode exists, but its measured projection and a single-mode drive model fall short of the observed growth.** The available 625-field histories store a norm, with no late W-resolved fields or velocities. They cannot determine which mode grew or its phase. The strongest mixed event occurs well after the 10% energy drop. It cannot be the cause of that earlier drop.

## Timing in the 625-field runs

Measurements (`series.txt`) use R640 and the completed R643 data at h=1, dt=.05. X below denotes the absolute R60 norm of W variation, combining displacement and velocity with weight 6.25. The twofold threshold and E100 baselines use medians from t=5000–20000. Peak gains use launch X. Times are sampled every 500. The stronger runs last 4 million and the weaker ones 2.2 million.

| Profile | W seed | First 1% loss | First 10% loss | X doubles | Peak gain | Peak time |
|---|---:|---:|---:|---:|---:|---:|
| Mixed | 10⁻⁵ | 934000 | 1184000 | 908000 | 8.11 | 1995000 |
| Mixed | 10⁻³ | 884000 | 1130500 | 1645000 | 34.76 | 3137500 |
| Pure | 10⁻⁵ | 294000 | 408000 | 394500 | 9.00 | 441500 |
| Pure | 10⁻³ | 308500 | 399500 | 378500 | 7.27 | 451000 |
| Weak | 10⁻⁵ | — | — | — | 1.39 | 14000 |
| Weak | 10⁻³ | — | — | — | 1.40 | 53000 |

Mixed behaves differently at the two seeds. At t≈1.1 million the median launch-normalized X is 3.96 for the smaller seed and 1.23 for the larger. At t≈2.1 million it is 5.46 and 3.07. Large amplification at 3.14 million occurs only in the extended observation window. The strong mixed peak is 1.221 in absolute units. X reaches 16.88% of the total R60 norm, versus 2.91% pure and .76% weak. These are norm ratios, not energy fractions. The departure from simple seed scaling and the different order of events preclude a common linear onset forecast from X alone.

## Frozen-core projection

For W momentum k the Hessian along a W-uniform field B gains gₖ B² where gₖ=(2−2cos(2πk/5))/8. I added that term to the outgoing radial [R641](../../round641/native/pencil.py) pencil, leaving the base profile and the diagonal term involving the graph acting on B² unchanged. In the inversion-even k=1 sector, h=1 dt=.05, the dominant constant-internal mode has these frequencies.

| Profile | R | Harmonic cutoff | Carrier | W pole | Difference ×10⁶ |
|---|---:|---:|---:|---:|---:|
| Mixed | 180 | 3 | .394606898 | .394612560 | +5.66 |
| Mixed | 180 | 4 | .394606898 | .394612606 | +5.71 |
| Pure | 180 | 3 | .394610873 | .394225994 | −384.88 |
| Weak | 320 | 3 | .407011670 | .407004233 | −7.44 |

The mixed pole has .99666 of its norm in the spatially varying, internally constant zero temporal harmonic and RMS radius 21.31. Its computed real part +2.29×10⁻⁹ at cutoff four would produce only 1.009× gain over four million. Its sign is too sensitive to cutoff to infer stability. The seed projection (`coupling.txt`) onto the leading radial shape and uniform internal component gives .243% of the initial squared W norm, with another .025% in the first overtone. This estimate uses the Gaussian seed and a normalized radial inner product, omitting sidebands and adjoint corrections. Explaining the smaller-seed mixed gain of 3.96 at 1.1 million entirely in the leading mode would need gain about 80 from its projected amplitude, or about 76 if the other modes remain at the early norm level.

## Local transfer test

For a trial perturbation uniform across x,y,z, the exact center matrix element is H(t)=⟨B M B⟩+g₁⟨B²⟩ with M the 125-label native graph. The extra diagonal term averages to zero. I measured this on [R644](../../round644/centers) seed 620 at r=1, the W-uniform reference through t=1.4 million. It matches the R629 record. R640 small-seed E100 differs from this reference by only about 1.5×10⁻⁵ averaged in absolute value over 1.0–1.1 million. Similar energies need not imply identical phases. The stronger R643 differs by .030 in the same interval, and its late peak lies outside this record.

In 400-unit windows I fit the phase slope of the z=2 vector overlap and the complex Fourier coefficient D of H at twice that carrier, jointly fitting a trend and harmonics one and three. The reduced test (`reduced.txt`) propagates the pair of conjugate amplitudes with diagonal ±iδ and off-diagonal iηD/(2ω) and its conjugate. Here δ is the frozen W-minus-carrier difference and η=.3152 is obtained by assuming the driving modulation follows the squared bound profile, normalized to unity at the center. This is a model of radial dilution. It lacks a measured radial driving field.

The median |D| rises from 5.5×10⁻⁸ in the first 100000 to 2.95×10⁻⁵ over 1.1–1.2 million. However phases vary. The actual conditional gain computed with this sequence peaks at 1.184, with final random-phase RMS 1.024. Removing radial dilution gives peak 1.73. Fixing the W frequency instead of tracking the carrier gives peak 1.09. The largest final gain in a constant detuning scan from −60 to +60 in units of 10⁻⁶ is 1.69. A deliberately phase-aligned drive with zero detuning gives 273. This contrast shows why using only the magnitude of the central modulation is misleading.

As an independent scale check, oddmeasure.txt (`oddmeasure.txt`) extracts the two dominant inversion-odd counter-neutral lines. The first R641 line starts at .394644, about 31.4×10⁻⁶ above the W pole. Projecting only its squared field onto the W radial shape gives a coupling scale 8.46×10⁻⁶ at t=1124000. The estimate uses the neutral mode graph eigenvalue g₁, frozen radial shapes and measured amplitudes. It omits other harmonics and changing detuning. It cannot establish a late resonance.

## What would resolve it

The direct test needs synchronous W Fourier amplitudes, conjugate velocities and the W-mean field at multiple radii, including before and after 1.65 and 3.14 million in the strong mixed launch. Compute the signed work from the time-dependent transverse Hessian and flux through R60 separately. A returning wave can grow the measured local norm even without local pumping. A second test is to replay the tangent field on the recorded evolving mean and compare measured phases with those of the pole pair. No GPU jobs were launched here.

The [protocol](protocol.md) predates the projection calculation. Run sh replay.sh for local scores, sh replay.sh full to regenerate pole files and sh fetch.sh to reproduce the compact on-host reductions of the archived R644 center data. The 700 MB raw trace stays on its host.
