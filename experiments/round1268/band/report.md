# Which extra waves change the scaling law?

At 101 internal sites, adding a tiny second harmonic left the measured exponent near 99. Moving the same added internal energy into harmonic 50 brought the exponent close to 1. Even moving it just one harmonic down to 49 gave an exponent near 3.

| Extra modes | Median exponent | Range | Median fractional drift at A/64 |
|---|---:|---:|---:|
| None | 98.996 | deterministic | 1.44 × 10⁻²³³ |
| 2 only | 98.990 | 98.968–99.024 | 1.45 × 10⁻²³³ |
| 49 only | 3.025 | 2.936–3.056 | 1.21 × 10⁻²¹ |
| 50 only | 1.004 | .885–1.129 | 1.27 × 10⁻¹⁶ |
| All modes 2–50 | 1.004 | .878–1.130 | 3.02 × 10⁻¹⁸ |

Each nonzero perturbation contributes 10⁻¹² of the primary harmonic's linear internal energy, excluding gradients. Use eight phases or complex directions per condition, step .025, time 100, A/64 and A/128 with A=.009208151015845567. Halving scales all amplitudes together. The exponent is computed within each seed before taking the median. The pure baseline repeats the same initial state. These small numbers come from integrating torque, so arithmetic checks on [uniform pure waves](../../round1269/direct/report.md) have a different scope.

## Why neighboring frequencies matter

At N=101 the indices 1+50+50 reach 101 in three factors. For 49 the combination 1+1+1+49+49 takes five. Dividing by the initial charge removes two powers. The measured exponents agree with these orders. With mode 2 the earlier [two-harmonic calculation](../../round1162/winding/report.md) predicts an eventual power of 49 for its aligned launch, even though the accessible finite-amplitude slope here is close to 99. A small coefficient and different phase conditions matter. Our measurements do not prove immunity to low harmonics.

Removing harmonic 50 from a broad perturbation still leaves combinations such as 49+49+3. The energy-matched median exponent is 2.912 over the primary amplitude range. This finite-range result needs to be distinguished from the small-amplitude limit. The complete table (`summary.csv`) includes both amplitude ranges and both normalizations. The finer step uses four seeds, so its raw median cannot isolate time discretization effects.

## Ten times the observation period

Article section 3 predicts the weak single-wave law over a fixed time. At N=101 with contamination norm 10⁻⁶ in the energy convention, the median exponent for all extra modes stays at 1.004 when the horizon grows from 100 to 1000. For harmonic 49 alone it changes from 3.025 to 3.006. The pure exponent shifts from 98.996 to 98.914. These use A/64 and A/128 at step .025.

Removing just harmonic 50 exposes a crossover. With matched amplitude norm, the same eight seeds give a median exponent of 1.916 at time 100 and 2.935 at 1000. Starting at A/512 instead gives 1.003 and 1.218. For the energy convention the A/64 values are 2.912 and 3.029. The smaller amplitude leaves room for a three-contaminant route, 49+49+3, to compete against two high harmonics and three fundamental factors. The two terms have distinct powers in both the perturbation ratio and the overall amplitude. [R1312](../../round1312/crossover/protocol.md) predicts a common scaling path and measures parity under reversal.

All 640 batches completed. The [paired audit](paired.py) found all 18,432 corresponding short-time rows identical in the longer runs. It excluded 72 pairs at or below the numerical floor and retained 378 complete groups. At N=101 with all extra modes and energy normalization the maximum absolute exponent difference over four matched seeds at the two steps was .202 for A/64, while the maximum relative peak difference was .569. These sensitivities limit a quantitative interpretation of single-seed results.

[Protocol](protocol.md) · [GPU implementation](band.cu) · [Queue](jobs.py) · [Analysis](score.py) · Matched comparisons (`paired.csv`). All 640 control comparisons with R1267 agreed exactly.
