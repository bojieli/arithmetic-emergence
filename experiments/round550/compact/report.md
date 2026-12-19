# R550 · Relative phase predicts the clock interaction

The R547 coefficient inferred by reversing the exterior wave predicts the phase contrast at a quarter turn. Across five common translations the interaction differs by **.0000805 ppm RMS** from that forecast, versus .026304 ppm RMS if the two sources simply add. The orbit averages agree more closely than the individual settings.

## Controlled phase rotation

In the R547 axisymmetric D260 BAB triple we rotated only the initial outer k=±1 exterior of B by multiplying the complex coefficient by i before reversal. Both field and momentum used the same smooth transition from 100 to 160. The ramp interpolates along a chord and changes the component magnitude within that interval. The positive-exponential Fourier convention means that reversal conjugates i to −i. check.py verifies the transformation and preservation of k=0 and k=2 on the input profile to within 5×10⁻¹⁷.

Write y(L,R) for the R88 clock residual measured at the intensity centroid over 900–1100 after subtraction of the incoming scalar, estimated kinematic term and matched uniform residual. Compare new pairs (i,i) and (i,1) with the original (1,1). The contrast

    C90 = [y(i,i) + y(1,1)]/2 − y(i,1)

cancels symmetric single-source contributions. A term C Re(L R*) predicts C90=C. R547 measured C through [y(1,1)+y(−1,−1)−2y(−1,1)]/4. A priori both a normalized cosine forecast and a projected nonlinear wave forecast were frozen. The test distinguishes this prediction from an additive model. One new angle cannot identify an arbitrary function of phase.

## Scores

| Pair | Measured mean ppm | SD | Projected mean | Projected centered RMS error | Empirical centered RMS error |
|---|---:|---:|---:|---:|---:|
| (i,i) | −.683937 | .270628 | −.657717 | .001302 | .000068 |
| (i,1) | −.696021 | .201022 | −.672286 | .001693 | .000049 |

The empirical forecast rotates translation harmonic 1 of the previously measured real-amplitude response, preserving the both-zero baseline pattern. Its target is the centered response only. All timing gates in protocol.md pass. The independent projection uses a fixed center, nonlinear response with spatial degrees through 8, separate source histories and matching radius 140. Its absolute timing retains a .024–.026 ppm bias.

| Shell | Measured C90 ppm | Real-sign C ppm | Projection C90 ppm | Cosine forecast RMS error |
|---:|---:|---:|---:|---:|
| 80 | −.02319022 | −.02319031 | −.02331948 | .0000802 |
| 88 | −.02630355 | −.02630364 | −.02635646 | .0000805 |
| 96 | −.02496028 | −.02496037 | −.02510710 | .0000805 |

At R88 the projected contrast's RMS error is .000590 ppm. Its j dependence is too large, with .000577 SD vs .000057 observed. The raw phase contrast contributes −.02377727 ppm and subtraction of shell and kinetic contrasts removes +.00240874 and +.00011754 ppm. Changing quadrature or derivative spacing moves C90 by less than .00000014 ppm on this grid. Changing the shell radius has a much larger effect. Near equality of the orbit means is a matched-grid observation.

## Motion and shape checks

The reflected j0 mixed preparation preserved the timing score to 3×10⁻⁹ ppm and reversed displacement to 3×10⁻¹². The common case has effectively zero motion. Mixed-case peak centroid displacement and speed are .0007675 and .0000907, with projected relative RMS errors 8.51% and .56%. The centroid is an intensity diagnostic sensitive to interference. On fixed spheres r20/40 at t400–1080 and j0, the complex quadrupole predictions are within .691% RMS in both cases. The mixed dipole error is 5.22%, increasing to 8.55% at r60. The common dipole vanishes by parity within numerical noise.

The intervention varies one component of the initial data at common internal translations and fixed geometry. No inference about generic clock universality follows directly. Files include protocol.md, forecast.py, predictions.txt, empirically frozen arrays, projection.sha256, compact observations in data/, score.py, timing.csv, summary.txt, sensitivity.py and sensitivity.txt. Use the round417 relational Python environment. The reference and uniform archives come from R547.

## Independent 60° follow-up

![Measured interaction contrasts and the cosine prediction](phase.svg)

The subsequent [60° experiment](sixty/report.md) tested absolute per-setting forecasts and a second relative phase. The measured contrast was −.01315178 ppm, compared with the precommitted cosine forecast −.01315182 ppm. Over the five translations the contrast had .0000493 ppm RMS prediction error, versus .013152 ppm for either zero or a constant equal to C90. Absolute per-setting timing errors were .0000326 ppm RMS for common 60° and .0000462 ppm for mixed 60°/0°. These are matched-grid errors. The contrast varies with the chosen finite shell.
