# How precisely must the alternating background be launched?

**A 0.1% initial amplitude error passes this short local test under slow balanced driving.** The failure forecast for that offset was wrong. The continuation in [longdetune](../longdetune/report.md) shows why this test alone is insufficient.

In even N³ periodic boxes we evolved the sector that is equal across all counters and symmetric under reflection of each axis. The two initial samples equal ±84.7944954564049 times a common gain, with signs alternating along each spatial axis and equal at both times. At κ = .25 and h = .19671567867310397 a unit Gaussian source (width 1.6, cutoff 8) minus a spatially uniform density of equal integral turned on over 816 ticks for N = 400 and 1,224 ticks for N = 600. Each trajectory then continued for 2,048 ticks. The balanced source and ramp are external controls.

Use a positive drive alone. For each eight-tick cycle at axial radii r = 8, 10 and 12 measure −4π × 1.01 × r² times the centered gradient of the cycle average, with sample spacing .2. The endpoint is the worst RMS deviation from one over these three radii among the last 64 cycles. We required errors below 2% for both signs of each amplitude offset and both box sizes.

Across gains 1 + δ with δ = 0, ±10, ±100 and ±1,000 parts per million, all 14 trials passed. The worst errors at −1,000, 0 and +1,000 ppm were 1.201%, 1.049%, 1.745% for N = 400 and 1.230%, .549%, .891% for N = 600. The two tuned traces exactly reproduce the R79 balanced slow-ramp binary samples. The different windows, radii, driving and geometry prevent attributing the difference from R75 to the ramp alone.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` in this directory. Full CUDA reconstruction uses `sh launch.sh 400` then `sh launch.sh 600` with cloudml GPU 2 enabled. Each binary has seven gains in ascending order, 2,048 ticks per gain, 81 axial samples per tick, little-endian doubles. The log records ppm, ramp length, tick and weighted spatial mean every 32 ticks. The raw data and protocol are local to this experiment.
