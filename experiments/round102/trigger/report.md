# Multiplication on separated plates with an unknown start

**The unwritten central plane recovered all 600 products modulo five.** At each announcement the eight-sample local gradient was within .287% of the prescribed inverse-square profile at radius 20. All 264 records with one or both inputs absent remained silent.

## What changed

R98 had missing detections and lacked sufficient gradient history for early decisions. We kept its driven shell, five counter values and finite separated plates. We increased the A amplitude from .50 to .80 and the measurement precision from 30 to 32 fixed-range bits together. This tests joint feasibility and cannot attribute the gain to either change alone.

For each side length 400, 500 and 600 the initial gains were respectively 1, 1.001 and .999. The 34-frame record begins with an undisclosed delay of 8 to 15 ticks. We wrote B of amplitude .05 at w = −5, then A two ticks later at w = +5. The detector lies at w = 0, centered 100 lattice steps from the source. Both inputs are one stride-five hop away. See R98 for the exact causal patch. Every monitored update stayed within the force windows.

## Decision

At each frame take the average over 500 readings at (100+x,5j,0,z), with x and j from −5 to 4 and z from 0 to 4. Weight each by cos(2πz/5) exp(−2πij/5). Rotate this complex mean by −2πk/5 for each candidate k. Require absolute real part above 10⁻⁸ and absolute imaginary part below tan(π/20) times the absolute real part. Announce k when it qualifies twice in a row. Only then compare k with ab modulo five and evaluate the local radial difference averaged over the last eight frames against its reference value .4/(4π × 1.01 × 20²).

The detector announced 3–15 sample ticks after A, excluding transport and processing. At thresholds 4 × 10⁻⁸ and 2.5 × 10⁻⁷ only 360 and 120 products respectively passed. A secondary replay replaced counter labels with each group’s range or mean absolute deviation. Both also recovered all products with all controls quiet, at lags 3–12 and 3–14 respectively.

These checks use one derivative at one radius and one prepared input geometry. They do not establish a radial law independently, dynamical gravity, or reliable computation at larger separation. R103 varies the latter directly.

## Replay

Run `python3 run.py` and `python3 unlabeled.py`. The 288 cases per size contain 34 frames each, with 500 rounded readings followed by two tensor-filtered averages in little-endian doubles. To regenerate records run `sh launch.sh N` for each side length.
