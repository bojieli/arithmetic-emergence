# R1186 | What shape does the forward clock have?

The initial spatial gradient is identical across the four preparations. Their forward components nevertheless differ in both amplitude and width. In the central free-carrier approximation, leaving the moving width spherical at W=70 produces a comoving axial width **78.26**. The contracted preparation brings it back to 70. Correcting only the rotation rate restores almost all the forward carrier amplitude but leaves the wider axial envelope.

|Launch|Rotation rate|Approximate forward amplitude|Comoving axial width|Equal-volume spherical width|
|---|---|---:|---:|---:|
|R1174 phase only|m|.947214|78.262|72.652|
|R1182 rate corrected|√1.25 m|1|78.262|72.652|
|R1185 contracted and advected|√1.25 m|1|70|70|
|R1187 rate and amplitude adjusted|√1.25 m|.945742|78.262|72.652|

Amplitudes are relative to the original launch peak. The finite-bandwidth calculation (`widths.csv`) gives R1174 forward peak intensities .89625 and .89685 for light and heavy. At the corrected rate they are .99887 and .99957. In either uncontracted case the bandwidth-adjusted axial widths are 78.21 and 78.24. The contracted widths are 69.96 and 69.99. [Derivation and method](methods.md)

## Known phase-only case

Compare the full moving solution to nonlinear radial evolutions using each effective shape, without a clock-rate fit. For the light object, the equal-volume spherical model predicts a worst error +1002.67 ppm on 6455–7574. The [measured R1174 peak](../../round1174/light/report.md) is +1146.82 on 6465–7584. The predicted whole-span error +75.09 ppm is below the observed +102.40. The common-interval RMS discrepancy drops from 349.47 ppm for the original rest trace to 48.52 ppm, while changing amplitude alone increases this discrepancy to 2684 ppm. Using the alternative curvature width 72.457 gives 172.61 ppm. This is a retrospective comparison of already-known data. Light results (`score-1174-1.csv`)

For the heavy packet, the equal-volume model misses most of the measured drift. Its matched slope is +1363 ppm versus a measured diagnostic +19118. The corresponding RMS discrepancies are 18574 ppm for equal volume, 17610 ppm for equal curvature and 19825 for the original rest shape. Changing only amplitude gets closer at 5903 ppm. The observed nominal phase has a reversal and a subthreshold dip. No admissible timing claim follows from this diagnostic. Heavy results (`score-1174-2.csv`)

At age 480 in the central comoving frame, the measured light amplitude at transverse radius ten is 1.2862 times launch peak, compared with .9047 from free propagation and 1.2899 from the equal-volume nonlinear solution. The corresponding heavy amplitudes are 3.9359, .9247 and 4.1753. Nonlinear focusing has already changed the packets substantially. The full one-dimensional profile magnitude residuals at this age are 5.36% and 15.12% for the two spherical models. Light slice (`slice-1174-1.csv`) · Heavy slice (`slice-1174-2.csv`)

The subsequent [R1189 angular calculation](../../round1189/anisotropy/protocol.md) retains the axial elongation explicitly. First forecasts (`forecast.csv`) · R1187 forecasts (`matched.csv`) · [CPU replay](replay.sh)

## Launch predictions and tests

These estimates use the prescribed launch amplitudes and widths before examining the new moving histories. R1187 was added as a separate lower-amplitude forecast. The summary (`summary.csv`) includes signed errors on the nominal trajectory and RMS disagreement on the same qualifying intervals, all in ppm.

|Light launch|Measured peak|Spherical prediction|Whole measured / predicted|RMS unchanged / volume / curvature|
|---|---:|---:|---:|---:|
|R1174 phase only|+1146.82|+1002.67|+102.40 / +75.09|349.47 / 48.52 / 172.61|
|R1182 corrected rate|−6263.67|−6387.72|−2729.24 / −2779.30|3183.57 / 56.50 / 183.11|
|R1185 contracted and advected|+36.43|−.002|+2.60 / −.001|11.13 / 11.13 / 11.13|
|R1187 reduced amplitude|+1391.10|+1243.19|+184.27 / +154.18|443.50 / 50.33 / 170.06|

The two uncontracted light forecasts pass the prespecified endpoint sign and RMS improvement tests. The R1185 control is identical to the stationary model by construction. It predicts near-zero drift and leaves a measurable residual of opposite sign. For R1182 and R1187 the volume predictions differ by at most .158 radians in accumulated phase, with relative amplitude RMS deviations of 2.14% and 2.00%. Residuals are systematic. Changing the width prescription shifts the worst predicted rates by hundreds of ppm. Keeping the axial elongation in [R1189](../../round1189/anisotropy/report.md) cuts the light RMS discrepancies further.

For the heavy packet, every uncontracted nominal observer fails the amplitude cut. The phase-only and reduced-amplitude launches also reverse phase. Treat all their nominal comparisons as diagnostics. In particular, the spherical R1182 model predicts a whole-span −16888 ppm. Admissible direct and delayed observers (`../../round1182/light/k2-receivers.csv`) instead give +1975 and +5149 ppm. Even on those measured trajectories the spherical residual (`delayed.csv`) reaches 23911 and 44544 ppm. R1187 similarly leaves direct and delayed errors near 20000 ppm. The contracted R1185 heavy nominal observer retains its signal and gives +.35 ppm whole-span, yet reaches +1075.85 ppm on a shorter interval. The spherical model misses that extreme. Clock transfer needs a local trajectory and a physically adequate model of how the core changes.

Run bash replay.sh to verify frozen files and recompute the comparisons. The secondary path inputs include the additional [R1189 heavy receivers](../../round1189/anisotropy/observed/).
