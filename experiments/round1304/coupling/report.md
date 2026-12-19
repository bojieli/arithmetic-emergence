# The coupling changes both binding and rate agreement

Final review of sections 6, 7 and 11. All six unperturbed grid and profile controls finished. The equilibrium preparation passes both individual rates and their difference at 500 ppm, retention, charge and readability for λ=0,.25,.5 on each grid. The following measurements use h=.5, dt=.0625 at rest. Each rate column gives the largest absolute fractional error in ppm on 1200-unit intervals after calibration. These are deterministic controls.

| λ | Ordinary | Central | Difference | Minimum fraction inside 24 |
|---|---:|---:|---:|---:|
| 0 | 391 | 265 | 322 | .51385 |
| .25 | 402 | 296 | 399 | .51382 |
| .5 | 408 | 357 | 465 | .50321 |
| .75 | 405 | 535 | 461 | .48389 |
| 1 | 371 | 835 | 880 | .45787 |

The original interaction at λ=1 fails concentration and timing. Its pair error matches the earlier solvers within 1.7 × 10⁻¹⁴ in fractional rate across all six controls. The decrease in pair error from .5 to .75 is a reminder that two wrong rates can agree. The .5 retention margin is small. The test changes the potential and introduces dependence on the label mean. It cannot demonstrate the same result for the original nearest-neighbor law. Results including perturbed launches (`snapshot.txt`).

The mean-only limit couples the modes through shared binding but removes a source of internal mixing. Insufficient excitation could hide graph edges. [R1313](../../round1313/shared/protocol.md) tests arithmetic inference on the same prepared clock. [R1314](../../round1314/mean/protocol.md) asks whether the observer can learn the coupling as well. Neither test includes acceleration.

## All 144 batches

Pair error was lower at zero than at one in all 144 matched comparisons. None increased monotonically over all five strengths. Among the .01 disturbances, at each of 0, .25 and .5 all 69 equilibrium trials (23 seeds on three meshes) passed the physical gates together. At .75 and 1 none did. The Gaussian passed none at any strength. The largest endpoint energy discrepancy was 1.36 × 10⁻⁷ or less. All 144 original-law retention checks matched within 6.17 × 10⁻¹⁵.

Section 11 asks for the same rules to sustain the clock and expose arithmetic. The shared label mean changes locality when λ differs from one. These physical successes motivate the observer checks above and a separate test of [stronger initial binding](../../round1342/binding/protocol.md) with the original local interaction.
