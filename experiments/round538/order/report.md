# R538 — What is needed to order local observations?

**The R535 ordering success requires much less information than its duration and force estimates.** On the same 1,920 triples an observer using only five aligned scalar readings and Euclidean separation gets every middle right. Even an uncalibrated rank vote achieves all 1,920 in this sample with 25 randomly chosen channels per trial. A separate test orders 33-frame records at moderate cadence without velocities, timestamps, force, neighboring cells or the cell graph. The reconstruction fails at larger gaps. The original unpinned model contains an exact periodic subspace where *every permutation* of seven distinct phase-space frames is compatible with the equations if observations can skip cycles.

## Paired comparison

Run the R535 generator and its actual inference routine with a callback on the shuffled local vectors. All statuses matched the archived orders.csv. Each frame is a synchronized R515 staggered cell with 625 real components. The candidate with the greatest distance between the other two samples is called the middle. For three samples this is the shortest path through all three up to reversal. For the aligned five take channels 0,125,250,375,500, varying the x residue with y,w,z held at zero. Each panel combines 240 trials across gradient coefficients 1 and .64 and locations 0 and 10. The mixed and coherent starts, time index, permutations and noise draws are identical to R535's. Several trials overlap in time.

| State | Gaps | Noise SD | R535 correct unique | Distance 625 | Distance 5 | First scalar alone | Uniform scalar mean score |
|---|---|---:|---:|---:|---:|---:|---:|
| Mixed | .05–.15 | 0 | 240 | 240 | 240 | 240 | 236.77 |
| Mixed | .05–.15 | 1e−5 | 238 | 240 | 240 | 240 | 236.80 |
| Mixed | .5–1.5 | 0 | 54 | 240 | 240 | 146 | 206.39 |
| Mixed | .5–1.5 | 1e−5 | 65 | 240 | 240 | 140 | 205.80 |
| Wave | .05–.15 | 0 | 240 | 240 | 240 | 240 | 235.75 |
| Wave | .05–.15 | 1e−5 | 240 | 240 | 240 | 240 | 235.97 |
| Wave | .5–1.5 | 0 | 240 | 240 | 240 | 240 | 203.66 |
| Wave | .5–1.5 | 1e−5 | 240 | 240 | 240 | 240 | 203.73 |

Uniform scalar mean score averages the number correct over all 625 scalar choices. A scalar suffices on any strictly monotone segment. At turning points it can mislead. The five-channel panel has shared calibration. In a follow-up remove calibration too. Each channel votes for the sample with its middle reading. Choose the largest vote count and reject ties. All 625 or a seeded random 25 without replacement achieve 1,920/1,920. Five random channels give 960/960 short and 936/960 long, including ties as failures. This rule tolerates any strictly monotone sensor function, including independent reversals, when there are no equal readings. With noisy readings the monotonicity statement applies to the recorded data before the sensor transformation. It does not promise immunity to new measurement noise.

R535 extracts a force ratio and durations from larger data and uses positivity as a validity test. Its invalid responses mostly reflect a failure of those additional tests. No such information is recovered by distance alone. For any positive constant c, x(ct) is the same unparametrized curve under acceleration c²F, even if every component is available. A spatial snapshot remains an imposed set of simultaneous readings.

## Longer records and sparse sampling

Evolve fresh states with the same orig force, unpinned, gradient coefficient 1. Mixed uses seed 538. Wave adds .401 to the initial phase. Use the identical seven-step stencil and 20-cell live reduction with sparse matrices, verified against the original acceleration at launch. Evolve to t=200 by position Verlet. At steps .0125→.00625 the relative energy discrepancies change from −1.16e−5 to −2.89e−6 for mixed and −5.86e−7 to −1.46e−7 for wave. These controls support aggregate comparisons. They do not imply indefinitely accurate trajectory phase.

Draw independent gaps uniformly from {1,2,3} × .05, .5 or 2, then a uniform feasible initial sample and a random shuffle. Each panel uses 100 overlapping trials, common windows between the two integration steps and the two models. Build a Euclidean minimum spanning tree. A degree above two is a rejection. A path counts as correct only if its edges coincide exactly with all true temporal adjacencies. No timestamps enter this inference.

| State | Gap range | 5 frames | 9 frames | 17 frames | 33 frames | 33-frame adjacency fraction |
|---|---|---:|---:|---:|---:|---:|
| Mixed | .05–.15 | 100 | 100 | 100 | 100 | 1 |
| Mixed | .5–1.5 | 100 | 100 | 100 | 100 | 1 |
| Mixed | 2–6 | 73 | 3 | 0 | 0 | .657 |
| Wave | .05–.15 | 100 | 100 | 100 | 100 | 1 |
| Wave | .5–1.5 | 100 | 100 | 100 | 100 | 1 |
| Wave | 2–6 | 93 | 60 | 1 | 0 | .623 |

This table uses 625 channels, clean, dt=.00625. For 33 frames, the exact hit counts are unchanged at dt=.0125 and under 1e−5 noise. At the widest gaps every 33-frame test was rejected. Some shorter sparse trials gave a wrong path without rejecting, including 26/100 five-frame mixed and 22/100 nine-frame wave. A path by itself is no certificate. At moderate gaps 25 random channels order 100 mixed and 96 wave clean 33-frame trials. Five random channels order just 36 and 55, while one orders 0 and 4. At short gaps one orders 64 and 72, five order all 100 in both. The ordered positions are reproducible locally only in some observation regimes.

Replacing each sensor's values by ranks across all frames before forming the tree on fresh trials gives 100/100 clean moderate-gap hits using 625 sensors in each state. With 25 sensors this falls to 100 mixed and 92 wave. At 2–6 gaps it scores zero in every 33-frame panel. Unknown monotone calibration need not prevent ordering. Ordinal sensors can still be insufficient at wide gaps.

### Why a distance baseline can work

For each cut between successive true samples i,i+1, if their distance is strictly smaller than every other edge crossing that cut, the cut property forces that edge into every minimum spanning tree. Hence the only tree is the chronological path. A sufficient short-arc condition is that all pairs of velocity vectors have positive inner product over the observation span. Then every nontrivial sum of consecutive displacements has strictly greater norm than any one of them by expanding its squared norm. This holds on a small enough window about any smoothly moving point with nonzero projected velocity. If each frame is perturbed by norm at most ε, every distance changes by at most 2ε, so a strict cut margin above 4ε preserves this argument. The criterion explains the source of information. It uses true order in its formulation and cannot be inferred from a path-shaped output alone.

## Reversal and an exact limit

At t=4 reconstruct synchronized momentum, negate it and integrate the dynamics back for four units. In all four state and step combinations the cell fields match the reversed forward record within 1.75e−13 pointwise. On equally indexed subsets of 5,9,17 and 33 frames, the tree restores the same undirected path. The Hamiltonian has an exact time-reversal operation (X,P)→(X,−P). From positions alone these two runs cannot reveal which endpoint was prepared. Reversal does not exchange distinct causal mechanisms inferred through an intervention. This test is about ordinal information, not interventional causality.

There is a stronger nonuniqueness result even with momenta. Repeat one identical cell along the live reduction. Set every component to zero except two at (x,y,w)=(0,0,0) and counter z=0 or 1. These two positions are not adjacent under any primitive hop, because all seven displacements are nonzero modulo five and change a spatial residue. G vanishes on the repeated cells. On each occupied component M(X²)=3X²/4, while zero components have zero force. The exact reduced equations are two uncoupled oscillators

    x″=−3x³/8.

Take x=A cn(A√(3/8)t | 1/2) and its quarter-period translate. The Jacobi function here satisfies cn″=−cn³. The period is T=4K(1/2)/(A√(3/8)), equal to 12.110765 at A=1. For n distinct equally spaced phase frames, any permutation can be embedded in strictly increasing times by adding the least positive phase increment modulo n for each step. Every gap then lies in [T/n,(n−1)T/n]. The positions, momenta, neighboring states and instantaneous forces are identical to those at these phases. periodic.py verifies all 120 and 5,040 embeddings for n=5 and 7. Even with constant but unknown gap and first frame specified, the six strides 1…6 modulo seven yield six compatible orders, three up to reversal. Evaluation of the full phase-space repeats agrees within 3.11e−15 for seven frames.

This is a special exact sector around X=0, with no argument that similar recurrence occurs on the mixed R535 trajectory. An independent check uses an exact four-phase discrete Verlet orbit at dt=.0125 with large amplitude √(2/(3/8))/dt, relative recurrence error 3.08e−16. The continuous-time counterexample needs no large amplitude. It disproves an assumption-free universal reconstruction guarantee. Bounding gaps relative to dynamical timescales, adding records of past interactions, or imposing initial conditions supplies additional information.

## Replay

Use sh replay.sh here with the local R408 environment. paired.py executes the R535 script with a logging callback and checks all historical statuses. model.py uses R515 inputs with the stated changes. paired.csv and long.csv archive decisions, and long.txt, ordinal.txt, periodic.txt and model.txt give summaries. The sampled trajectories themselves are stored locally. Trials reuse dynamics and should not be treated as independent worlds or statistical confidence levels.
