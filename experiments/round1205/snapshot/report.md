# One delayed position frame per intervention recovers a running clock’s graph

At delay 0.01, all 160 noisy trials recovered every edge of a moving clock at absolute position errors up to 10⁻⁹ drawn uniformly. The stationary control also passed all 160. At 0.02 even the eight noiseless permutations all failed. A derivative calculation predicts the transition between these delays. One frame means **all 125 channels for each of 16 interventions on reset copies**. The earlier [forward measurement](../../round1204/probe/report.md) needed five frames per intervention.

## Detector and estimator

Use the completed-square dynamics of [R1183](../../round1183/response/report.md), with h = 0.5, B = 0.95 and Ωh = 0.8. The 125-label graph has four neighbors per label and M equal to its Laplacian divided by eight. Generate the stationary and translating first harmonic using [the R1204 clock](../../round1204/probe/active.py), evolve until time 30, then probe the grid site closest to the nominal center. Neighboring fields, velocities and edge variables must match across resets. The graph and its channel permutation remain fixed within a trial.

Label channels arbitrarily from 1 to 125. For k = 1,…,4 set pᵢ = iᵏ modulo 127 in the range 0,…,126 and bᵢ = √(1+pᵢ/127). Change the field locally by u b, once each for u = −2a, −a, a, 2a with a = 0.125. At common delay d record just the positions Yᵢ(u,d). Define

    C f = [−f(−2a) + 2f(−a) − 2f(a) + f(2a)] / (12 a³).

With F = 1+2/h⁴ = 33, estimate each integer sum of neighbor codes by

    Ŝᵢ = 4pᵢ + (16·127/bᵢ) 2 C Yᵢ / (F d²).

Round once, then reduce modulo 127. Newton's identities give the polynomial with the four neighbors as roots, as in the [decoder](../../round1204/probe/probe.py). Test four distinct neighbors, symmetry and no loops. Score exact adjacency against all 250 hidden undirected edges. The estimator needs no initial position or velocity measurement. It requires calibrated offsets, a delay standard, persistent channel identities and the specified sparse force law.

## Why one delay works

C annihilates degree 0, 1 and 2 and returns one on u³. The initial field is affine in u. Initial velocity is independent of u. At the probe site the acceleration A is cubic, with C A = −F b M(b²)/2 from the onsite interaction and the two spatial bonds. Its time derivative, the jerk, has degree at most two. The force contains cubic and linear terms in positions plus terms bilinear in position and edge coordinates. Its time derivative multiplies their derivatives by velocities and edge velocities that are held fixed at intervention.

At fixed a and finite h, smooth short-time evolution then gives

    2 C Y / d² = C A + d² C X⁽⁴⁾(0)/12 + O(d³).

Thus Ŝ−S = K d² + O(d³), with Kᵢ = 16·127 C Xᵢ⁽⁴⁾(0)/(12 F bᵢ). This proves eventual noiseless recovery for each fixed smooth initial state in exact arithmetic. The cancellation would require rechecking for velocity-dependent interactions or readjusted edge variables.

If each position error is bounded by ε, the added error in Ŝᵢ is bounded by

    2032 ε / (F a³ bᵢ d²).

The absolute weight sum is 1/(2a³) and the bound can be attained by matching the weight signs. For fixed noiseless numerical bias βᵢ = Ŝᵢ−Sᵢ, every sum therefore rounds correctly if

    ε < F a³ d² minᵢ [bᵢ (1/2 − |βᵢ|)] / 2032,

where the minimum includes all codes and must be positive. Evaluating this radius requires hidden truth. It assumes exact subsequent arithmetic and treats numerical records as given. Short delays amplify position noise. Long delays bring in higher force derivatives.

## Frozen sweep

The [protocol](protocol.md) and [primary program](snapshot.py) were [hashed](freeze.sha256) before scoring. Eight random permutations each used 20 independent noise arrays per positive level, with normalized arrays reused across settings. Counts agreed between motion and rest, so the table reports one state at a time. Bias is the largest absolute pre-rounding sum error in motion.

| Delay | Bias | Exact noiseless / 8 | ±10⁻¹⁰ / 160 | ±10⁻⁹ / 160 | ±2×10⁻⁹ / 160 | ±3×10⁻⁹ / 160 |
|---:|---:|---:|---:|---:|---:|---:|
| .001 | .00198 | 8 | 0 | 0 | 0 | 0 |
| .002 | .00791 | 8 | 3 | 0 | 0 | 0 |
| .005 | .04944 | 8 | 160 | 0 | 0 | 0 |
| .010 | .19770 | 8 | 160 | 160 | 46 | 0 |
| .0125 | .30886 | 8 | 160 | 160 | 144 | 4 |
| .015 | .44466 | 8 | 160 | 156 | 97 | 16 |
| .020 | .79010 | 0 | 0 | 0 | 0 | 0 |
| .025 | 1.23369 | 0 | 0 | 0 | 0 | 0 |
| .030 | 1.77505 | 0 | 0 | 0 | 0 | 0 |
| .040 | 3.14901 | 0 | 0 | 0 | 0 | 0 |

All delays failed at ±10⁻⁸ and above. No structurally valid but incorrect graph appeared among 28,960 decodes (`results.log`). The moving worst-case radius across permutations at .01 was 9.777×10⁻¹⁰, slightly below the level that passed every random draw. On permutation one alone it was 1.11685×10⁻⁹. With adversarial signs 98% of that radius passed and 102% failed for the unfavorable sign.

The prior trajectory used RK4 step h/8. The 81-site periodic patch used eight RK4 steps per probe. At most 32 nearest-neighbor stages can influence the measured site, excluding artificial boundaries. On the first moving permutation, halving the history step changed the peak bias at .01 from .180042502 to .180042477. Doubling the number of probe steps gave .180042495. Even at 16 steps the position update propagates by at most two sites per RK4 step because the forces use only positions and edge coordinates. The wider 64-stage crude bound alone would not suffice.

## Sensitivity and retrospective prediction

At d = .01 halving a reduced the deterministic peak error to .16594 but changed recovery at ±10⁻⁹ from 20/20 to 0/20 on the first moving permutation. A common 0.1% error in delay calibration failed for either sign. At 0.05% the sign mattered. Independently disturbing the intended offsets with one fixed pattern passed at ±10⁻⁹ and failed at ±3×10⁻⁹. The maximum intended offset is about .35 against a clock oscillation amplitude of .0088. The setup involves substantial intervention and extremely accurate reset and readout.

After scoring, [leading.py](leading.py) differentiated the force twice at intervention, independent of observed frames. For strain g and edge coordinate z, Y = z + D(g²)/2 gives Y″ = z″ + D((g′)² + g g″). Product differentiation of the flux g(B+DᵀY) and onsite force gives K without fitting a delay curve. The largest |K| was 1977.63. The per-permutation predictions √(0.5/max|K|) ranged from .015901 to .016786. New simulations just outside these predictions succeeded 8/8 at .015742 and 0/8 at .016953. Optimizing the leading approximation to the worst-case noise radius selected .01138, predicting 1.03104×10⁻⁹ against the measured 1.03140×10⁻⁹. These are retrospective checks (`leading.log`) using known dynamics and states. They give no certified truncation bound or universal optimum.

The result identifies a graph under strong measurement assumptions. It does not identify unique arithmetic from unrestricted dynamics, infer it passively or show that any one probed clock survives.

## Replay

Run sh replay.sh here with the project R408 Python environment and NumPy. Primary data (`answers.csv`) store the signed margin radius only on noiseless rows. The [replay](replay.sh) regenerates the CSV and checks both text logs. Both reproduced locally.
