# R973 · Accumulated age from launch through coasting

**The R945 tracked clocks retain a measurable contribution from the launch pulse.** At strength .008 the corrected mean age shifts over 480–680 are −9510, −9534 and −9513 microtime for W, M and P. The integrated point model predicts −9479. Omitting the neutral contribution while keeping the same accelerating trajectory gives −8440. The finite-body model predicts the corrected means to 2.25 microtime RMS.

This is a retrospective check of R945. The earlier R945 rate scores were known. R970 forecasts (`forecast.txt`) and the scoring code (`freeze.sha256`) are frozen before production data. The late test is pending.

## What was measured

Use the [R950](../../round950/age/report.md) launch origin and isolated calibration with no restart. The raw R941 readout maps projected phase to an isolated W phase coordinate. Its causal correction accumulates dC/(1+g) with the original species-specific R941 tangent coefficients. Each reading is inverted using its own same-species isolated trajectory. Nominal sample times enter the evaluator. The full isolated orbit, trained coefficients, synchronized calibration and the R36 moving tracker are supplied. The fixed-site control removes tracking. Only exposed samples through the current reading are needed for the online accumulator.

Age shift is a clock's accumulated age minus simulation time, scaled by a million. Rate shifts are slopes in ppm. All quoted means and slopes retain the original launch offset and use inclusive windows. We report both RMS across three means and RMS over all species and samples because oscillations can average away.

### Why the neutral pulse matters

In wave coordinates let b=−ε[F(t+X)−F(t−X)]/2 for the R945 smooth step rising from 225 to 375. Integrate X′=v, v′=−(1−v²)(b_X+v b_t)/(1+b) and τ′=(1+b)√(1−v²) from rest. Although b(t,0)=0, the moving receiver samples a nonzero field. To second order v=εF and X=εA with A the integral of F. Then

    τ−t = ε² [½∫ F² dt − A F] + O(ε⁴).

The term from b alone is −ε²∫ A F′ dt to this order. At .008 direct integration yields −1038.98 microtime from b√(1−v²) through coasting. Mean shifts over 480–680 are −9479.39 for the exact point model, −9479.48 for the expansion, −8960 for an instantaneous kick at 300 and −8440.41 for the kinetic term on the exact point path. The near agreement of the first two means limits what can be established about higher orders.

### Finite-body prediction

Rerun [R946](../../round946/impulse/report.md) radial dynamics at h=.5, dt=.0625 through 1080 using degrees 1 and 3 and their quadratic monopole. Save the full 125-channel isolated center A and second-order perturbation

    Z = monopole + x (scattered dipole gradient − F′) + ½ x² A″.

Here x is the first-order R36 axial displacement from six centroid iterations, and A″ is the isolated radial second derivative. At the fixed site use only the monopole. The bare neutral gradient drops out of the overlap projection but can affect normalized features. Differentiate each accumulated readout on A ± 10⁻⁷ Z using the model's own isolated orbit. Multiply by the derivative of that readout's isolated inverse and by ε². No empirical offsets or fitted rates enter the forecast. Halving the differentiation step changes tracked high-strength predictions by less than .003 microtime. R946's original 1520-frame overlap coefficients agree within .000074 through 1072. The larger discrepancy printed for the entire series is confined to the final eight excluded frames where inverse spline boundary conditions differ. Audit (`audit.txt`)

## R945 results

| Strength | Clock | Mean raw | Mean corrected | Corrected minus point | Corrected minus finite | Corrected rate ppm |
|---|---|---:|---:|---:|---:|---:|
| .004 | W | −2366.66 | −2377.56 | −7.69 | +0.50 | −8.131 |
| .004 | M | −2369.12 | −2383.61 | −13.75 | +0.54 | −7.932 |
| .004 | P | −2364.54 | −2378.27 | −8.41 | +0.58 | −7.873 |
| .008 | W | −9466.56 | −9510.12 | −30.73 | +2.09 | −32.523 |
| .008 | M | −9476.39 | −9534.33 | −54.94 | +2.26 | −31.726 |
| .008 | P | −9458.08 | −9513.04 | −33.66 | +2.38 | −31.492 |

The corrected mean bias against the point model is below .59% for each clock. At .008 the correction improves rate RMS against the point prediction from .521 to .450 ppm while worsening mean age RMS from 14.46 to 41.21 microtime. The corresponding finite-model mean errors are 2.18 and 2.25. At frame 680 corrected age biases against point are −439, −215 and −382, much larger than window means. The high-strength corrected means differ from four times their low counterparts by at most .108 microtime. This scaling check does not bound grid error.

| Corrected tracked RMS over all samples at .008 | Point | Finite | Sudden | Kinetic only |
|---|---:|---:|---:|---:|
| 225–375 | 172.85 | 2.36 | 303.51 | 552.37 |
| 375–480 | 308.08 | 5.87 | 595.19 | 1074.00 |
| 480–680 | 311.42 | 8.93 | 638.80 | 1122.11 |

The pre-pulse interval 0–175 has zero bias to the displayed precision. Fixed-site corrected means at .008 are +5412, −5442 and +23710 microtime. Even the sign is unreliable as the clock moves off the detector. The finite model reproduces much of that location dependence. It predicts a probe reading and has no certified remainder bound. This test alone cannot separate intrinsic aging from every dynamical change of the readout.

## Frozen R970 test

For .008 at 900–1072 the point mean is −22471.27, slope −31.9997 ppm and terminal shift −25223.25. The [protocol](protocol.md) tests absolute mean residuals below 1% for each tracked corrected clock and lower RMS error from the finite model for each tracked readout.

| Clock | Finite raw mean | Finite corrected mean | Corrected rate ppm | Corrected at 1072 |
|---|---:|---:|---:|---:|
| W | −22397.11 | −22536.07 | −31.881 | −25167.55 |
| M | −22479.00 | −22498.98 | −31.925 | −25082.17 |
| P | −22472.48 | −22463.29 | −32.002 | −25560.98 |

Run from project root with the R417 environment or set PYTHON. The archived finite traces suffice.

- `sh round973/coastage/replay.sh` verifies hashes and reproduces historical results (`historical.txt`).
- `sh round973/coastage/replay.sh freeze` prints the model forecasts alone.
- `sh round973/coastage/replay.sh future` scores the three R970 high .npy records, checks the early field against R945 and prints changes in bias, peak fractions and model comparisons.
- From this folder run `../../round417/relational/.venv/bin/python -B audit.py` for the independent control comparisons. Optional traces.sh rebuilds the finite traces from R946's compiled higher solver. Preserve frozen files when testing a rebuild in a separate sibling directory.

## R970 outcome

All three records (`future.log`) pass the frozen tracked tests. Corrected means W/M/P are −22531.46, −22494.47 and −22454.31 microtime. The largest relative departure from the point mean is .268%. Finite predictions reduce RMS mean errors from 45.55 to 3.79 raw and 38.51 to 6.39 corrected. Fixed-site corrected peak fractional error across means reaches 9.805, so the tracked detector is consequential. Individual terminal readings have larger fluctuations than the window means.
