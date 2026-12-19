# R804 · Counting cycles from ordered snapshots

**The ordered real mass-block vectors carry a usable cycle count without timestamps when sampling is sufficiently dense.** Across all 36 archived trajectories, every subsequence starting at frame 40 with gaps of one to seven stored frames stays within 1.327 radians of the dense R796 reference through 240. A gap cap of eight permits a half-cycle slip. These are numerical bounds on these finite traces. An observer given only order cannot verify the gap cap or infer an absolute elapsed time.

## Detector

After the supplied spatial tracker and known 14-dimensional projection, retain only the ordered real vectors. At each step add the principal angle

    δ(a,b) = arccos[(a·b)/(|a||b|)].

Count each crossing of a multiple of 2π. The sphere detector needs one previous vector and an accumulator. It does not consult timestamps, number of omitted frames, launch settings, carrier frequency, phase reference or speed. A common orthogonal change of basis and arbitrary positive gains per observation cancel. Exactly zero amplitude leaves the angle undefined. 

For a circular trajectory in an arbitrary two-plane through the origin, the geometric increment equals the unsigned phase increment whenever the latter is below π. For a fixed centered ellipse, monotone phase increments below π also give monotone geometric turns below π, but fractional turns are distorted. Offsets, rotating planes, changing shape and reversals can cause accumulated error. A secondary detector projects each successive pair onto the dominant uncentered plane of the last eight available vectors. A third fits a unit ellipse in that plane when an eight-vector window and positive quadratic form of condition number below 100 are available, falling back to the plane otherwise.

## Frozen test and results

[Protocol](protocol.md) fixed before evaluating the algorithms. This retrospective test reuses R792, R793, R795 and R798. All 36 distinct rest and moving records are included. For each gap cap draw 100 gap sequences with independent uniform integer gaps from 1 through the cap and include the designated endpoints. Apply the same masks across bodies. Compare at each retained observation with the dense [R796 causal estimate](../../round796/causal/report.md), both registered to zero at 40. These scores compare two measurements of the same oscillator. They offer no independent test of a time-dilation law. Counts over masks quantify sensitivity, with shared records and correlated samples.

| Through 200 | Gap cap | Half-cycle slips | Drift ≥.25 rad | Endpoint count wrong | Worst drift, radians |
|---|---:|---:|---:|---:|---:|
| Sphere | 5 | 0 | 1713 | 100 | .785 |
| Plane | 5 | 0 | 1002 | 0 | .727 |
| Ellipse | 5 | 0 | 483 | 115 | .703 |
| Sphere | 7 | 0 | 1735 | 250 | .940 |
| Sphere | 10 | 2606 | 3592 | 2616 | 15.816 |
| Sphere | 18 | 3600 | 3600 | 3600 | 52.546 |

Each row covers 3600 cases. Half-cycle slips mean maximum absolute disagreement ≥π. A complete-count mismatch can occur even with tiny drift if the reference endpoint falls near a cycle boundary. All 100 primary count errors at 200 involve balanced P rest, with reference 63.152 rad just above ten cycles and mean error −.362 rad. At 240 the primary counter gets all 3600 endpoint counts right while 1874 miss the .25 rad precision threshold. Endpoint counts alone thus hide substantial fractional errors. Under uniform dense sampling 17 of the 36 primary records miss .25 rad by 200. Shape distortion matters even at high cadence.

For XY moving W at h=.04 and the highest launch speed, raw charge phase trails R796 by 20.55 rad at 200 and 35.57 at 240. Mean sphere endpoint differences at cap five are +.048 and −.223 rad. The fastest XY P at h=.04 has worst primary drift .785 rad by 200. As a post-score check, estimating the offset perpendicular to the trailing eight-point centered plane reduces the balanced P rest drift bound on sampled masks from .376 to .016 rad and the worst sampled XY error to .608. The recentered variant still misses .25 rad in 952 cases. Offset test (`offset.txt`)

## Exhaustive check after scoring

The primary detector is additive over retained edges. For each integer index j define the error on an admissible edge i→j as the measured principal angle minus the dense phase increase. Starting at zero at frame 40, propagate the maximum and minimum path sums over all predecessors at most g frames away. Every allowed prefix ends with exactly one such edge. Taking extrema over all endpoints gives a worst-case drift without drawing any masks. The calculation uses floating point on recorded vectors and the reference, with no interval rounding certificate. The 240 envelope allows skipping 200 as well.

| Gap cap | Peak by 200 | Peak by 240 | Traces allowing π slips by 200 | Traces allowing a count error at 200 |
|---:|---:|---:|---:|---:|
| 3 | .750 | .758 | 0 | 0 |
| 5 | .825 | .872 | 0 | 1 |
| 7 | 1.157 | 1.326 | 0 | 4 |
| 8 | 4.736 | 5.938 | 10 | 14 |
| 10 | 29.842 | 37.321 | 36 | 36 |

For a resting W oscillator stepping around .407 radians per stored frame, eight steps span 3.26 radians. Shortest-arc sampling folds this across π. A strictly order-only observer has no general repair. In the synthetic controls, forward .6 rad steps and .6+2π rad steps yield identical observations with signed advances 41.4 and 474.94 rad, respectively. A reversed and a backtracking sequence both produce 41.4 rad of counted travel although their signed advances are −41.4 and −.6 rad. Thus the chosen event clock discards handedness and cannot distinguish recovered cycles from repeated traversals of a partial arc.

Even if phase were recovered perfectly, assigning any increasing time labels to the same sequence preserves its geometric counts. Mapping these counts to durations requires a dynamical calibration, a reference system or explicit sampling information. The supplied centroid also remains a spatial measurement involving a chosen tracker. The result is limited to a local internal cycle counter on that track under a sufficiently dense sampling assumption.

## Replay

Run `sh round804/events/replay.sh`. Set PYTHON to a NumPy/SciPy interpreter if needed. [Event code](events.py), all mask summaries (`events.csv`), results (`results.txt`), controls (`controls.txt`), [path recurrence](envelope.py), bounds (`bounds.csv`) and [offset code](offset.py) are archived here.
