# Reflection reduces charge drift but misses the clock target

Article sections 3, 6 and 7. The reflection and central translation forbid the fifth harmonic in the launch phase. The [initial torque calculation](analytic.md) agrees with 32-phase sampling. Over 4800 units case 4 reduced maximum fractional charge change by about 35% relative to case 3. Its peak still exceeds .1%. Its largest individual clock error rose from 643 to 2237 ppm. No launch met both charge and timing criteria.

| Launch | Peak charge change | Minimum retained | Peak pair ppm | Peak individual ppm |
|---|---:|---:|---:|---:|
| 0 original | .267% | 54.65% | 2221 | 1337 |
| 1 even ordinary only | 2.067% | 60.87% | 1998 | 1441 |
| 2 odd central only | .117% | 50.37% | 1517 | 1276 |
| 3 prior cancellation | .252% | 60.23% | 643 | 643 |
| 4 reflection, smaller projection | .164% | 52.63% | 1900 | 2237 |
| 5 reflection, larger projection | .262% | 48.04% | 1143 | 1451 |

Case 2 gave the least charge change even though it lacks the combined reflection condition. The phase-independent term can survive, and forbidding an individual harmonic need not reduce the maximum of the full sum. [R1333](../../round1333/phase/protocol.md) resolves the signed phase dependence on three grids.

All six readings were usable. Endpoint energy discrepancy stayed below 1.5 × 10⁻⁷. Cases 0 and 3 reproduced the shared R1321 measurements. The available case 0 R1316 GPU check agreed within 10⁻¹⁴ in charge and retention and 10⁻⁹ ppm for pair timing. The case 3 GPU comparison was pending at initial scoring. [Protocol](protocol.md) · All measurements (`summary.csv`) · Checks (`compare.txt`)
