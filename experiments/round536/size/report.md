# R536 — Width perturbations reduce the slow clock discrepancy

At measured speed near .435 the original modulo-five interaction supports two measurable rates on freely evolving clocks without an initial boost contraction. Holding integrated oscillating power fixed in the continuum preparation reduced the period separation and brought the paired breathing rate within .4% of the prediction in every registered window and detector. Both predictions in [the protocol](protocol.md) passed.

| Profile | Rest period | Moving period | Moving signed period split, amplitude → width | Slow rate error, amplitude → width | Carrier offset with width |
|---|---:|---:|---:|---:|---:|
| Mixed | 708.44 | 789.24 | 3.151% → .048% | +5.125% → −.319% | −94 ppm |
| Uniform | 724.25 | 807.37 | 3.025% → .009% | +4.523% → −.394% | −93 ppm |

Peak estimates over 200–2050. Periods in the first two columns use width perturbations. Errors in the slow rate divide the rest-to-moving period ratio by the prediction from measured velocity, then subtract one. Carrier offsets are in units of rest rate. Starting at 400 yields −.358% and −.296%. All width fits span at least 2.048 cycles with less than .38% spread across starts and detectors. The individual sign rate discrepancies stay within .535%. Across all moving width trials the largest period split was .078%, compared with a minimum 2.388% for the amplitude launches. The largest rest split was .695% versus a minimum 3.375%.

[R530](../../round530/signed/report.md) showed that shrinking amplitude alone preserves most of the paired discrepancy. Changing the direction of perturbation can suppress it. The intervention also changes the excitation of other internal modes. These data support a contribution from interference in the subtraction. They do not isolate conserved power as the unique cause, prove spatial convergence, or select the common propagation speed. The field and momentum norms are fixed by radial scaling in the continuum before grid sampling. Neither total energy nor an exact continuous charge is held fixed.

Run score.py here with the R408 Python environment. In the records (`scores.csv`), ref=True denotes R526 with its R518 reference, and False is this width intervention. Summary (`results.txt`). [R546](../../round546/transfer/protocol.md) tests transfer.
