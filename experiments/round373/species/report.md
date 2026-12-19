# Changing the carrier harmonic

The same R372 canonical dynamics was initialized on the lowest branch with label 2 instead of 1. The charged cell frequencies at rest in vacuum are .415627 and .359436 respectively. The launch and readout use the second harmonic and its square. Neither the graph generator nor the force was relabeled. Compare vary.cu with ../../round372/canonical/vary.cu.

All nine R20 movers met the same joint criteria. Final retention 81.9–85.2% was lower than the first species. The largest absolute fractional rate error was .000308 and the largest relative slowdown error .00505. Free movers kept under 51% and all more than doubled their RMS widths. The timing result holds across these two prepared branches, at different speeds for the same launch gradients. This motivates the speed-matched comparison. The three numerical settings are controls on each trajectory, not independent statistical replicates.

Replay with bash check.sh using the same output conventions as R372.
