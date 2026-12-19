# R941 · Correcting an internal clock without a time grid

**The R939 shape correction works on the archived pulse tests with a clock that reads only the exposed channels online.** The historical differential RMS falls from 14.65 to 4.99 ppm using intrinsic training and a causal accumulator. With evaluation windows chosen in clock turns it falls from 14.88 to 4.95 ppm. The observable remains a calibrated phase reading. A comparison clock is needed to evaluate its accuracy.

## What is supplied

The detector sees the 125 simultaneous real channels in order at a fixed site. It needs a launch event, the k=2 projection, a known clock profile, an isolated calibration curve and sufficiently frequent samples to resolve winding. As in [R922](../../round922/latent/report.md), project the complex k=2 vector onto its launch direction and unwrap the angle. Call this φ. Before deployment, assign the common coordinate C using the isolated W orbit with its local ellipticity removed. Pair C with the phases and normalized features of isolated W, M and P. This table requires simultaneous isolated calibration observations. No elapsed intervals enter it. The archive is dense, and sparse calibration is a real limitation.

Normalize the current field by its channel mean as in [R939](../../round939/scale/report.md). The five features are neutral-channel variation, k=2 and k=1 norms, circularity and concentration of k=2. Interpolate the isolated features and C at φ using 16 reference knots. Compute g as the fitted linear combination of the feature differences. For the online variant emit

    C_corrected = C_start + ∫ dC / (1 + g).

The integral is trapezoidal in successive exposed C readings. This treats g as fractional excess rate and assumes a small residual. No online reference, future exposed sample, sampling interval or incident waveform is used. Prefix and direct sparse replay checks pass. Prior calibration over the full range is required. For queries near its boundary the interpolation code shifts the 16-knot stencil inward and permits extrapolation. Scores exclude the final eight archived frames to avoid this boundary.

### Intrinsic training

The [initial test](protocol.md) retains R939 coefficients, previously learned with uniform time. The [second fit](training.md) uses only A and Y, the isolated state and tangent response from R858's radial simulations. It never reads the saved age response for fitting. Differentiate φ and normalized features by symmetric perturbations A ± .001Y. Differentiate the two isolated splines C(φ) and F(φ) in φ to obtain

    δC = C′(φ) δφ
    X = δF − F′(φ) δφ.

Fit δC slope per unit isolated C to the parabolic average of X over ten W turns. Use integration weights from actual C differences, half-turn spacing of window starts from turn 32 through 250, RMS-normalized columns and the R939 singular-value cutoff .001. Thus the rate target and averaging variable can both be learned from ordered phase readings. A and Y themselves come from a dynamical model integrated in external time. This experiment does not derive a physical time law from ordering alone.

## Historical transfer

Use R860/865, R872, R864 and R856 with [R936 windows](../../round936/readout/holdout.md). Compute individual residual rates against the isolated W calibration label in the evaluator, differences M−W and P−W for each pulse sign, and half the difference of opposite signs when available. The early R864 record contributes a single sign. The criterion is a factor-two reduction in pooled odd or single differential RMS. Windows overlap. The trajectories and R939 scores were already known.

| Fixed-site method | Individual ppm | Signed contrasts ppm | Odd or single ppm |
|---|---:|---:|---:|
| R939, original time grid | 10.31 → 3.97 | 14.09 → 5.30 | 14.64 → 4.89 |
| R939 coefficients, phase window fit | 10.30 → 3.93 | 14.07 → 5.25 | 14.65 → 4.86 |
| Intrinsic training, phase window fit | 10.30 → 3.98 | 14.07 → 5.36 | 14.65 → 4.99 |
| R939 coefficients, online accumulator | 10.30 → 3.93 | 14.07 → 5.26 | 14.65 → 4.87 |
| Intrinsic training, online accumulator | 10.30 → 3.98 | 14.07 → 5.37 | 14.65 → 4.99 |
| Intrinsic accumulator, windows in turns | 10.50 → 4.02 | 14.36 → 5.34 | 14.88 → 4.95 |

The window-fit method uses a corresponding isolated reading during evaluation of each window. The accumulator can be run alone. Its emitted rate is scored against the independently indexed isolated W record only afterward. The windows in turns use the uncorrected exposed C divided by 2π over 35–46, 39–46, and where available 47–58 and 58–69. These are post-pulse windows chosen by analogy to the historical intervals. Five- and fifteen-turn **training** widths give 4.56 and 5.75 ppm on the historical fixed-site differential window-fit test. Original coefficients (`intrinsic.txt`), training (`training.txt`), accumulator (`integrate.txt`)

There are failures even with dense observations. On the R872 echo M−W window 600–712 the intrinsic accumulator worsens +2.20 to +6.24 ppm. On the same P−W window it improves +18.45 to +9.45 ppm. Correcting post-pulse slopes does not recover all prior lost age. For example, R872's accumulated P−W odd differential at 712 increases from .312 to .422 milliradians. Accumulated checks (`memory.txt`)

## Sampling and calibration limits

Independently thin each exposed history before measurement. Counts below are masks passing the factor-two differential criterion out of 100 for intrinsic training. No erased sample contributes to the accumulator. The same archived histories underlie each mask.

| Acquisition | Historical windows | Windows in turns | Median corrected RMS, turns |
|---|---:|---:|---:|
| 10% random deletion | 100 | 100 | 4.97 |
| Gaps 1–2 | 100 | 100 | 5.00 |
| Gaps 1–3 | 99 | 99 | 5.09 |
| Gaps 1–5 | 48 | 53 | 7.28 |

A separate co-read window-fit test also thins the calibration tables, leaving the exposed acquisitions at gaps 1–2. Calibration deletion of 10% gives 20/20 passes. Calibration gaps 1–2 and 1–3 give 16/20 and 6/20. The calibration table and ellipse may use future isolated samples because they are prepared offline. The R939 coefficients are available for a control only. Retraining the intrinsic model on a single irregular radial sequence with gaps 1–3 yielded 5.66 ppm, a limited sensitivity check. Masks (`masks.txt`)

A synthetic dilation of ±.0031655 with seventh-degree waveform resampling changed the intrinsic accumulator slope by less than .019 ppm relative to the uncorrected clock across W, M and P. The raw evaluation already differs by about .55 ppm from the intended dilation due to the intrinsic coordinate and interpolation. This is a check of preserved dilation, without a sub-.02 ppm absolute accuracy claim.

## Real-source motion control and prospective checks

On R902 at separations 200, 240 and 300 and windows 720–900 and 900–1072, compare M−W with the R911 predicted return. This **additional evaluation** uses an external, time-labeled source model. At tracked centers the intrinsic accumulator yields 35.17 ppm raw differential RMS, 20.55 after subtracting return and 3.22 after also correcting shape. At the original fixed sites the analogous values are 42.53, 28.75 and **266.99**. A moving receiver leaving the fixed site is a major failure. Supplying tracked channels requires a spatial tracker. Controls (`controls.txt`)

[Prospective protocol](prospective.md) and hashes (`future.sha256`) freeze R938 and R920/R928 checks before inspecting measured results. R938 input was unavailable at freeze. No claim here uses those panels. Run from project root with the R417 environment or set PYTHON.

- `sh round941/intrinsic/replay.sh` reproduces the historical checks.
- `sh round941/intrinsic/prospective.sh triple` scores the R938 pair once available.
- `sh round941/intrinsic/prospective.sh pairs` scores the R920/R928 records as they become available.
