# R810 · Counting without a supplied mass eigenspace

**A plane learned from the last eight local snapshots recovered all 3,600 complete cycle counts at frame 200 for gaps of one through five.** By frame 240 it missed 161 counts, exceeding the 1% tolerance. Its largest phase disagreement was 1.75 radians, below the half-cycle criterion. Simply removing the common channel mean failed even the half-cycle criterion. The externally supplied mass projection in R804 substantially improves reliability.

## What the detector receives

Each snapshot contains 125 real values simultaneously at a supplied moving center. The detector receives their order. The [detector implementation](detector.py) has no mass matrix, graph, channel labels, velocities, sampling times or frequency inputs. Subtracting the instantaneous mean assumes that an additive background has equal response in all channels. The channels need comparable gains and a consistent correspondence across observations. The upstream tracker still uses a k=2 spatial power centroid. Scoring uses the dense R796 causal phase, including its graph and uniform cadence. Both measures come from the same data.

The primary detector adds the principal angle between successive mean-subtracted vectors. The plane variant forms the Gram matrix of at most eight trailing such vectors. The top two eigenvectors multiplied by the square roots of their eigenvalues give the projections of the snapshots onto the strongest two channel directions. Compute the angle between the final pair projected into this shared plane. Accumulate only that increment. No sign alignment between windows is required. The affine variant estimates directions from temporally centered records and projects the original mean-subtracted endpoints. Two controls use raw vectors or successive differences, with the latter registered at its second reading. These are unsigned path distances, so monotone traversal and sufficient sampling remain necessary.

## Fixed retrospective test

[Protocol](protocol.md) was set after R804. The same 36 distinct R792/R793/R795/R798 trajectories and identical random masks are used. For each of 100 masks draw integer gaps from 1 through 5, including 40, 200 and 240. Errors are measured from registration at 40 at every retained reading. A slip means absolute drift of at least π radians. A complete count error means a different integer part of the accumulated phase divided by 2π. Masks share trajectories and are sensitivity tests.

| Detector | Slips by 200 | Drift ≥.25 rad by 200 | Count errors at 200 | Slips by 240 | Count errors at 240 |
|---|---:|---:|---:|---:|---:|
| Raw vectors | 3600 | 3600 | 3600 | 3600 | 3600 |
| Successive differences | 1444 | 3600 | 1886 | 1500 | 1643 |
| Mean removed | 208 | 2154 | 400 | 299 | 903 |
| Eight-record plane | 0 | 1169 | 0 | 0 | 161 |
| Affine plane | 0 | 1853 | 158 | 0 | 471 |
| R804 mass block | 0 | 1713 | 100 | 0 | 0 |
| R804 mass block and plane | 0 | 1002 | 0 | 0 | 0 |

Only the learned eight-record plane passes the graph-free counting threshold through 200. None passes both endpoints. At 240, balanced P .30 alone accounts for 98 errors with a mean positive shift of .190 rad, due to ending close to a cycle boundary. In contrast, the fastest XY P, h=.04, has maximum drift 1.745 rad yet only three endpoint count errors. The 208 primary slips by 200 all occur for fast XY P at .42 or .50. For .50 the primary detector gains about 3.9 radians on average by 200. Per-trace data (`scores.csv`)

The [R804 path recurrence](../../round804/events/envelope.py) applies directly to the two pairwise detectors. Searching all subsequences starting at 40 with gaps ≤5, the mean-removed detector reaches 6.803 rad drift by 200 and 8.953 by 240. The corresponding R804 mass-block maxima are .825 and .872. Densely following an oscillation containing higher modes can overcount the length of its path. More samples alone cannot fix this. The learned plane uses history and lacks that recurrence guarantee. Even the dense eight-record plane slips once by 240 and, at gap cap 10, 2495 of 3600 samples slip by 200. Full bounds (`bounds.csv`)

## Post-score tests

* [Longer memory](extension.md) normalizes each mean-subtracted vector before learning a 16-record plane, so arbitrary common positive gains cancel. On fresh masks with seed 810 at gap cap 5, there are no slips and 47/61 count errors at 200/240, with peak drift .870/.910. The same model slips on two dense records. Subtracting only temporal window means from the raw vectors instead gives 3595 slips by 200. Results (`ext.txt`)
* [Geometric sampling](trigger.md) commits a landmark when the unit-normalized direction has turned at least π/4 relative to the previous landmark. The detector uses a plane from the current observation and up to seven preceding landmarks, applying a provisional angle from the last landmark until the next commit. On dense traces and fresh masks with caps 5 and 7 there are no backwards ticks or slips through 240. At cap 5 there are zero wrong counts at 200 but 123 at 240. Peak drift reaches 2.823 at cap 7. Exploratory variants reused the original trajectories. Results (`trigger.txt`)
* Calibration tests (`calibration.txt`) on ten masks per trace confirm that a fixed permutation and time-dependent uniform additive offsets change the primary and both learned planes by less than 10⁻¹² rad. Multiplying all channels per snapshot by a shared varying positive gain changes the eight-record plane by up to 2.64 rad because it reweights the fit. The normalized 16-record variant is unchanged. Fixed unequal channel gains from a single lognormal draw at log standard deviation .05 change the unnormalized plane by up to .251 rad. At .5 all 360 cases slip for all three detectors. These are perturbation examples, not noise guarantees.

Counting the real channels on a provided path can therefore dispense with the explicit spectrum for some regimes. Results remain sensitive to the orbit, observation gaps, sensor geometry and accuracy target. Ordered data cannot exclude a complete missed revolution between observations, distinguish reversals using these unsigned increments or assign a duration without additional references.

Run `sh round810/local/replay.sh` from project root. [Scoring](score.py), summaries (`results.txt`), [calibration](calibration.py), [longer memory](extension.py) and [geometric sampling](trigger.py) use only local archived traces, NumPy and SciPy.
