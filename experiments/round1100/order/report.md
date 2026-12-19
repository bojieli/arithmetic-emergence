# R1100 | A clock from ordered local observations

**The receiver can recover elapsed age without seeing the time between packets.** It needs the sign of rotation, a calibrated frequency and a bound on the largest gap. It also needs a separate circuit to keep it near the core. All twelve native kick and boost trajectories across the available grids passed 500 ppm between events 200 and 880 with every deletion pattern retaining those events, event zero and gaps of at most twelve samples. The same native calibration failed on all enhanced D preparations. The observations come from the [R1092 trajectories](../../round1092/persistence/report.md), whose previous results were known before this test.

## Measurement boundary

The R1092 [seven-site network](../../round1092/persistence/network.md) acquires complex 25-vectors from nearby sensors along its causal tracking path with fixed latency 20. Its intensity controller and sensor grid still use regular sampling. The stored compact R1092 phases had already been unwrapped. To avoid giving the clock implicit winding information, [extract.py](extract.py) reconstructed the raw vectors from those same sites, verified the full consecutive phase against the archive, and saved only complex vectors. Omissions and the error bounds below apply to the transmission link after acquisition. The reference age is for the path where the fields were sampled. Reception occurs later.

At the far end the receiver sees the vectors in order. It receives no trajectory, position, times, step count, packet sequence numbers, delays or markers for the scoring windows. It reports a reading on every packet. The evaluator alone uses the sum of √(1−Δx²) over unit intervals along the actual acquisition path. Errors below are one million times the fractional discrepancy in elapsed age. This differs from the R1092 fitted phase slope test. A 500 ppm pass requires amplitude above 5% of the initial amplitude and overlap above .9 throughout the observed interval.

## Registered inverse calibration

The [protocol](protocol.md) and [reader](reader.py) were frozen before reconstructing the vectors. Add the positive angle of each consecutive Hermitian overlap. Invert cumulative phase on a stored native A rest curve, assigning unit duration to successive calibration samples. Initial age is zero. Inversion evaluates the clock at the age indicated by its own phase. Reading the two event ages and taking their difference requires no fitted speed. A secondary column replaces the rest curve by that of the actual preparation and grid.

|Moving preparation|Native calibration P / M / W, ppm|Matched calibration P / M / W, ppm|
|---|---:|---:|
|A native kick|−111 / −115 / −63|−111 / −115 / −63|
|B analytic boost|−30 / −25 / −10|−30 / −25 / −10|
|C diluted|+55,887 / +55,899 / +24,376|+42 / +76 / −22|
|D enhanced|−32,598 / −29,836 / −13,790|+462 / +291 / +112|
|E mean removed|−377 / −339 / −122|−3 / +36 / −106|

Base grid, complete stream, events 200–880. Nine of fifteen moving clocks pass with native calibration, four within 100 ppm. With the preparation's own rest trace the counts rise to fifteen and nine. PC and MC **rest** records fail the 5% amplitude check although their moving records pass it. No complete moving record extrapolates past the calibration. Native calibration on base C and E rest trajectories requires endpoint extrapolation, up to age 932. The complete age table (`ages.csv`) includes all rest, grid and mask results with signed-angle controls.

**A calibrated rate is preparation dependent.** PD's native calibration already errs by −32,771 ppm at rest. Correcting the clock by its own rest curve moves PD near the threshold, with +462 ppm at base, +453 ppm at half step and +750 ppm at finer space. The grid-dependent change of outcome is real for this measurement. The geometry calculation (`geometry.csv`) explains 268 of the 289 ppm shift. Speed fluctuations penalize the path age relative to the straight path between endpoints. By concavity the difference is nonnegative and to second order is duration × Var(v) / [2(1−mean(v)²)^(3/2)]. For PD the speed standard deviation increases from .01493 to .02395 and the age penalty increases from .104 to .268. Using straight-line endpoint age instead gives +291 and +312 ppm. These target definitions answer different questions.

**Acquisition matters.** Over the full 0–880 period base A and B clocks overshoot the actual path age by 2,306–2,915 ppm. Comparing to straight-line age instead gives −50 to +14 ppm. The detector starts stationary, accelerates and catches the traveling packet. During capture the packet phase does not measure the receiver's own path age accurately.

## Missing packets

For each moving A and B trajectory all 32 irregular masks with gaps 1…12 passed. The largest shift from the complete record was 1.535 ppm. With signed principal angle the same 384 trials all failed. Positive orientation is extra information. Regular stride 16 lost up to one full turn before the first scored event, which could cancel in an interval comparison. Stride 20 lost 43 or 44 turns and all twelve timing tests failed despite good amplitude and overlap.

[Dynamic programming](bounds.py) bounds all masks, extending the registered random stress test. Each possible next packet adds the positive overlap angle on that edge. At each packet keep the smallest and largest cumulative angle over its twelve possible predecessors. Repeat independently up to 200 and from 200 to 880. For endpoint phase x and interval advance y with lower and upper bounds, monotonicity of the calibration R gives

    R(x_min + y_min) − R(x_max) ≤ elapsed ≤ R(x_max + y_max) − R(x_min).

On all available grids the resulting bounds (`bounds.csv`) enclose A moving errors in −133.34 to +2.85 ppm and B in −29.78 to −10.27 ppm. Each trajectory's deviation from its own complete interval is ≤2.56 ppm. Every admitted edge and amplitude passes the usability cuts. D motion stays between −32,645 and −13,783 ppm. These are floating-point bounds on the recorded vectors, with substantial margin to the decision thresholds.

## A simpler receiver with one frequency

In a secondary test, [clock.py](clock.py) fixes the direction to the first vector divided by its norm. It projects each new vector onto that direction, adds the positive angle between successive scalar projections and divides the accumulated phase by the original R494 frequency, .394591845 for P/M or .407 for W. It needs no rest trajectory, fitted rate, path or timestamps. Fixed projection makes the phase telescope exactly when the true advance stays within one positive turn between packets. In contrast, successive vector overlaps retain a small dependence on the intermediate directions.

I expected at least one A or B interval to exceed 100 ppm with the input frequency. **All twelve passed** between 200 and 880, worst case 92.61 ppm. The native rest curve is unnecessary for this particular test. Applying P's frequency to W instead gives roughly 31,400 ppm. Omitting an advance bound also fails identifiability. A harmonic of period 16 sampled 45 times at strides 4 and 20 yields bit-identical ordered vectors in the [numerical example](controls.py). The two ages are 176 and 880. Even an exact rest calibration cannot distinguish them from those packets alone.

### Starting late

The [late-join test](late.md) restarts this receiver independently at every possible starting event from 200. Every one of the 231,540 positive-duration intervals through 880 per trajectory was evaluated. On all thirty moving records the projection magnitude stays above .989 times the packet norm and every successive projected phase increment is between .319 and .378 radians. Every admitted gap of at most twelve therefore advances less than 2π. The same interval readings hold for every such omission pattern, by telescoping.

|Preparation|Smallest duration above which all intervals pass 500 ppm, inclusive|Same for 100 ppm|
|---|---:|---:|
|A native kick on all three grids|368|668|
|B boosts|10|80|
|C diluted|None|None|
|D enhanced|None|None|
|E mean removed|600|None|

All interval summaries (`late.csv`) include the 100, 300, 500 and 680 duration extremes. A 100-unit interval in P reaches +887 ppm. All D intervals lasting at least 500 miss by ≥13,763 ppm in magnitude. These duration thresholds describe this finite sample. There are only thirteen possible durations at or above 668. Shorter-run failures and long-run passes are both important.

### Perturbed packets

A [conservative perturbation bound](noise.md) permits arbitrary complex errors with norm ≤1% of each transmitted vector, including the anchor. The normalized dot product before noisy renormalization moves by at most 2ε+ε² in the complex plane. Given noiseless projection magnitude at least p, each angular error is at most arcsin((2ε+ε²)/p). Twice that error is below the forward and winding margins on these data. Intermediate angular errors then cancel, leaving only the terminal angular error because the first packet projects onto itself. Amplitude and projection remain above the usability thresholds. Across every cold start and duration ≥500 the worst bounds (`noise.csv`) at 1% are 444 ppm for A and 149 for B. At duration 680 they are 176 and 107 ppm. This leaves noise in the steering and upstream sensors outside the guarantee.

## Reproduction

Run `bash replay.sh` here with the R408 Python environment available. It checks the [initial hashes](freeze.sha256), subsequent control hashes and all 60 compact vector files. The verification (`verified.txt`) checks every sampled bounded mask against the computed envelopes and replays 120 extreme intervals through the streaming interface with irregular gaps. The numerical discrepancy from the batch computation is below 10⁻⁸ ppm. The [raw-vector extraction](fetch.sh) is optional and depends on volatile R1092 remote storage. All scoring works from the local files. No GPU evolution or article edits were made.
