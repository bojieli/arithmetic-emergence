# R1107 · Preserving launch energy three ways

The question was whether the improved moving-clock timing in [R1103](../../round1103/moving/report.md) requires changing the field amplitude. We kept the initial peak fixed and reduced either every width by γ^(−1/3) or the longitudinal width by γ⁻¹. The first comparison changes the cloud's size isotropically. The second contracts it along the direction of motion. The same-domain amplitude control multiplies the moving field by γ^(−1/2) at unchanged width. The phase gradient and motion rule use the same speed and mass for all three preparations.

The [protocol](protocol.md) was frozen before seeing any new results or the .3 amplitude transfer. Both velocities use symmetric axial boundaries and matching unmodified rest references. The original equal-amplitude, equal-width data remain a control. All three interventions preserve the initial integrated rotation of the selected harmonic and leading energy γE₀. They still differ slightly in gradient and quartic energies. The [integrated identity](mass.md) shows that the axial preparation has **exactly E₀ in the nominal moving frame** in the continuum, while retaining a small residual frame momentum. This is a statement about initial data only.

## Timing and localization

The lab score measures γ times the moving-to-rest ratio of least-squares phase slopes minus one, in parts per million, over t=2,000–8,000. A pass requires absolute error at most 500 ppm and minimum signal amplitude at least 5% of launch. The age score uses the corresponding rest age at each moving time. The final column separately tests the largest absolute error of the [R1106 inverse clock](../../round1106/age/report.md) over all integer-endpoint windows spanning at least 1,000 proper-time units.

| Speed | Launch | E100 retained | Lab ppm | Age ppm | Worst inverse ppm |
|---|---|---:|---:|---:|---:|
| .2 | Original | 82.00% | −484.8 | −505.8 | 1,643.9 |
| .2 | Amplitude | 82.60% | +110.8 | +89.8 | 626.4 |
| .2 | Isotropic | 82.89% | +44.2 | +23.1 | 507.8 |
| .2 | Axial | 82.89% | +42.8 | +21.8 | 507.7 |
| .3 | Original | 81.47% | −1,184.4 | −1,231.0 | 3,180.4 |
| .3 | Amplitude | 82.75% | +222.9 | +176.2 | 398.2 |
| .3 | Isotropic | 82.99% | +63.0 | +16.4 | 186.1 |
| .3 | Axial | 83.01% | +55.5 | +8.9 | 200.4 |

**All six prepared launches passed the primary slope test and improved on the original.** Both width changes gave smaller absolute slopes than reducing amplitude at each speed. Their difference was 1.33 ppm at .2 and 7.49 ppm at .3. The spreads across all three preparations were 67.97 and 167.39 ppm. Both pairwise targets held. The axial launch had the smallest absolute lab deviation at each speed. This ranking is specific to the long slope. At speed .3 the isotropic launch had a smaller worst interval error than the axial one.

At .2 the three prepared launches all exceeded 500 ppm on at least one eligible interval. Even the smallest miss was 7.7 ppm. At .3 all three passed the interval check. Speeds used different longitudinal boundaries. This comparison cannot establish improved accuracy with increasing velocity. [R1109](../../round1109/isolation/protocol.md) separately tests the boundary effect. The corresponding measured-centroid age slopes differ from nominal age slopes by less than .3 ppm on these six prepared runs.

The integrated initial energy differs from γ times the unmodified rest reference by at most 57 ppm in all six preparations. Every run, including the two original controls, passed the current threshold at all 21 late samples. Every signal exceeded the minimum amplitude for timing. Late E100 is the median enclosed energy inside radius 100 about z=vt from 6,000 through 8,000, expressed relative to each launch energy. The nearly identical E100 fractions do not guarantee equal timing.

As an exploratory shape check, the ratio of axial to transverse energy widths after rescaling z by γ at .3 changed from 1.00005 to 1.00105 for the axial launch and from 1.04053 to .98920 for the isotropic launch. This compares the initial value with the late median on lab slices. The axial launch retained a more isotropic profile by this diagnostic. Its advantage in long-window timing over isotropic shrinking remained small.

## Scope and replay

The three launch families all alter the initial state by construction. Neither fixed rotation nor equal leading energy by itself has been isolated as the mechanism. These tests use the same ideal commuting sector, symmetry constraints, observer path and duration as R1103. The narrower comparison warrants a different test that varies the integrated rotation at fixed energy. Long-lived nonlinear behavior outside this sector remains open.

See full scores (`results.log`), shape measurements (`shapes.log`), [reproduction notes](reproduce.md) and archived data (`compact`).
