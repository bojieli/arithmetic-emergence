# Pulse shape transfer of the focused two-mode clock

## What was held out

The [frozen protocol](protocol.md) and checksums (`freeze.sha256`) fixed the incoming profiles and all primary tests before the new evolutions. Each uses [R1234](../../round1234/compact/report.md)'s width multiplier 1.0378017 and chirp 1.3275456. Both oscillations inhabit the same 25-label field. The two-unit delayed steering rule and matched stationary phase and scalar calibrations are unchanged. Only the incoming neutral profile and its corresponding validation reference were changed. These shapes were withheld from the R1234 preparation calculation. The project had investigated sine pulses elsewhere.

Take y=√.95 t−x−96. On 0≤y≤64 let ρ=1+bF with b=−.2 or .25. Elsewhere ρ=1. Use the following shapes in the order encoded by the historical column named `sine` in scores.csv (`scores.csv`).

1. Sine squared, F=sin²(πy/64).
2. Two adjacent quintic hats of equal peak and lengths 32 and 32.
3. Two hats with lengths 40 and 24.
4. Two hats with lengths 24 and 40.

Each hat rises according to 10u³−15u⁴+6u⁵ over its first half, with u rising from 0 to 1, then falls symmetrically. The displacement in units of √.95 and the extra indicated age at 240 are both predicted to be

    D = ∫(ρ²−1) dy / (2√.95) = 32(b+kb²)/√.95.

Each profile has mean one half over its support, giving ∫F dy=32. Direct integration gives ∫F² dy=64k where k is 3/8 for sine squared and 181/462 for every quintic sequence above. Thus each doublet preserves the single quintic's offset. Its shorter ramps test whether the local detector can still follow the transient. This challenge keeps the known start, propagation direction, total length, peak and 256-unit observation horizon.

## Transfer results

**All 16 combinations of shape, sign and resolution passed every primary gate.** Across the 6,443,425 overlapping intervals of at least 32 analytic time units, neither individual rate nor their difference exceeded 500 ppm against either timing reference. These intervals share records and do not constitute independent draws. The table gives maxima across both signs. Analytic timing uses the incident scalar along the measured path. Measured timing uses the local mean field and the matched stationary scalar calibration. Each phase separately uses its own inverse stationary phase to indicate an age.

| Shape | Analytic ppm h=.25 | Analytic ppm h=.125 | Measured ppm both | Pair ppm both | Largest absolute position error |
|---|---:|---:|---:|---:|---:|
| Sine squared | 49.39 | 34.28 | 23.77 | 9.66 | .02571 |
| 32 + 32 | 169.67 | 119.83 | 114.31 | 14.19 | .09099 |
| 40 + 24 | 271.20 | 194.25 | 189.26 | 14.88 | .09363 |
| 24 + 40 | 278.30 | 202.94 | 189.64 | 13.23 | .09575 |

The largest absolute age error at 240 was .001147 or less, against the .05 limit. Minimum steering margin .70149, zero clipping, amplitude fraction above .8338 and phase turns .0702–.1284 radians met the original tests. The radius-24 fraction reached its minimum at launch, .804696 coarse and .805858 fine, for both current and initial nonneutral energy. During 96–168 the smallest launch-relative fraction was .81092 on sine and .85143 on the doublets. The unchanged 50% test therefore also passes. From 200 to 256 even the worst short-detector error falls below 8 ppm. See summaries (`summary.txt`) and individual records (`scores.csv`).

The four-unit delayed phase-only control passed sine for all signs and resolutions, then failed all twelve doublet cases. Its worst measured timing error was 4887.66 ppm while its age errors at 240 stayed below .00095 and its pair errors stayed below 14.75 ppm. Close agreement between the two readouts and the correct final offset can coexist with substantial transient timing errors. The lag-only and fixed controls failed all 16 full tests.

## Diagnostic after freezing

[transfer.py](transfer.py) integrates g(y)=∫₀ʸ(ρ²−1)dy′/(2√.95) in closed form. Along the observed detector x(t) define T=t+g, X=x/√.95−g. The analytic center has X=0. The solver's prescribed path satisfies this relation to within 10⁻⁹. Along the measured path, a first estimate of timing loss is the rate of T relative to accumulated √(ΔT²−ΔX²) over the sampled chords. For the negative 24 + 40 case the fine-grid peak is 192.14 ppm. Directly evaluating the two phases on the prescribed path gives at worst 41.56 ppm there. On the delayed detector they reach 202.94 ppm. The coarse equivalents are 196.62, 103.01 and 278.30 ppm. This suggests a contribution from following the transient and another sensitive to resolution. Maxima from different readouts or intervals cannot simply be added. Diagnostics (`transfer.txt`) include sampled relative total energy drift below 7×10⁻¹⁰.

This is a finite-duration transfer test of a calibrated measurement scheme. It assumes specified mode projections, field velocity, a stationary control and two known amplitude bounds. It does not establish persistent localization, adaptation to unknown launch times or reliable timing at arbitrarily short pulse widths.

## Replay

Run `sh replay.sh` here to verify frozen inputs and reproduce archived scoring and diagnostics. Saved-record replay passed locally. Run `sh replay.sh full` to regenerate all sixteen evolutions using [launch.py](launch.py), local clang++, NumPy and SciPy. Temporary compiled files are removed after simulation.
