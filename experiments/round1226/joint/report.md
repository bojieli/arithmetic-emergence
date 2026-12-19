# Recovering all internal connections on copies of a pulsed clock

The same evolving field can carry the two clock readings and reveal the arithmetic graph under intervention. At time 240 the two phase offsets for the positive pulse were **9.012792 and 9.012817**. A second run with a negative pulse gave **−6.052354 and −6.052351**. We also recovered all 250 undirected edges on reset copies of each state both during and after passage of the pulse.

## What the detector sees

We replayed the [R1223 experiment](../../round1223/combined/report.md) at h=.25 and A/16. Its first 20 recorded channels agree to within 2.11×10⁻¹⁰ with the archived trajectories. The [instrumented solver](dump.cpp) also saves field positions, velocities and both sets of bond variables near the predicted detector at times 128 and 240. Each saved patch includes 73 spatial sites. At the earlier time the local mean field is 1.23781 or .79988 depending on the pulse. At both times the deviations across the internal labels have standard deviation below .00038. Readout checks (`check.log`).

The 25-component state depends on x and z and is constant across y. Copying it over y gives the exact unperturbed 125-component state. The X and Y links lift separately, with Y changing z by x. Subsequent interventions break that reduction. The [test code](test.py) evolves all 125 components on the patch. Eight steps of four-stage RK4 use at most 32 neighboring sites to either side. Doubling the number of steps on a padded patch changed the noiseless center readings by less than 3.2×10⁻¹⁵ for the first permutation.

We use [R1205](../../round1205/snapshot/report.md) with the spatial coefficient 1+2/h⁴=513. The observer gets one delayed 125-component reading for each of 16 offsets, returning to the same state each time. Channel identities are persistent but scrambled. The estimator uses no true graph or positions in the hidden group. It assumes degree four, equal weights, known dynamics, noise scale for testing and precise field manipulations. The evaluator compares its reconstruction against the hidden adjacency. For each successful noiseless reconstruction the first positive band has rank 10 and the normalized unordered row matches all 18 reference bins. The [group argument](../../manuscripts/01-arithmetic.md) applies under its symmetry assumptions.

## Recovery counts per state

Four permutations each use 20 uniform noise patterns. The same patterns are reused over all six states, including the resting control. All states had identical counts at the primary amplitude.

| Delay | Noiseless | ±10⁻¹⁰ | ±10⁻⁹ | ±3×10⁻⁹ |
|---:|---:|---:|---:|---:|
| .0025 | 4/4 | 80/80 | 80/80 | 0/80 |
| .005 | 4/4 | 80/80 | 80/80 | 80/80 |

At one quarter of the offset strength on the positive pulse at time 128, the .005 detector recovered 68/80 at ±10⁻¹⁰ and none at ±10⁻⁹. Applying no offset produced no valid graphs. No valid incorrect graphs occurred in the tested set. The unchanged primary offsets are hundreds of times larger than the internal clock signals. A successful intervention does not leave the clock intact. Calibrated timing by itself also works on the commuting control, so it does not identify the group.

[Protocol](protocol.md) · Scores (`scores.csv`) · [Verification](check.py). Run sh replay.sh here, moving patch_*.npz aside to regenerate the three histories. The solver and checks use the original research directory structure.
