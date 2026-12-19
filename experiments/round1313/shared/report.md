# Graph recovery and clock accuracy overlap at intermediate coupling

All 147 batches finished, including the [recovered worker](repair.md). All 15 R1304 checks matched exactly. Worst endpoint energy discrepancy was below 1.02 × 10⁻⁷. The zero probe never yielded an accepted graph. For each probe and noise level below the denominator is 72 trials, consisting of 24 paired seeds on each of three meshes.

| λ | Low noise .003 joint | Low noise .01 joint | Higher noise .003 joint | Higher noise .01 joint |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| .25 | 48 | 72 | 0 | 0 |
| .5 | 69 | 72 | 0 | 41 |
| .75 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 |

Noise bounds were 10⁻⁶ and 10⁻⁵. At .01 low noise both intermediate settings passed 24/24 on every mesh. At zero coupling the physical criteria passed but the observer always abstained. At .75 and 1 the graph and readout passed all disturbed low-noise trials while timing and the physical test failed. No accepted graph was wrong in this set.

Sections 2, 4, 6, 7 and 11. A force depending on the internal mean can bind the carriers but it changes locality. The spatial coefficient is shared by construction. The observer knows λ here. [R1314](../../round1314/mean/report.md) tests that assumption, [R1329](../../round1329/persistence/protocol.md) extends the observation time and [R1351](../../round1351/oriented/protocol.md) tests an alternative launch under the original interaction.

[Protocol](protocol.md) · Detailed results (`snapshot.txt`)
