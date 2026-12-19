# Finite propagation in a routed arithmetic operation

We separate a combinatorial question about moving labels one edge at a time from a dynamical question about what happens to the wave while the routing is active. The identity of a completed group word is insufficient to answer the second question.

## Model of a control layer

Use the vector-counter graph of [R54](../../round54/vector/report.md) and [R56](../../round56/leftgate/report.md), with visible coordinates modulo 150 and three internal coordinates modulo 5. Its group law is
$$(x,z)(y,w)=(x+y,z+w+3x\times y).$$
A microscopic directed link is a **right** multiplication by a signed coordinate step. A routing layer is a permutation in which each vertex sends its two state values to itself or to one microscopic neighbor. It permits simultaneous sending and receiving, with one temporary buffer per site. These are global, synchronized, position-dependent operations with the exponent of the current power broadcast in advance. The controllers do not receive the answer. The physical field continues to use the R52 long steps and nearest edges. Only the controller is restricted to microscopic edges.

The target is left multiplication by $ne_j$ with $n=\pm1,\pm2$. It is a symmetry of the free dynamics. A direct right power adds the opposite central increment. The missing correction is $-n x\times e_j$ modulo five, because $2\cdot3=1\bmod 5$.

## Exact construction and depth bounds

For each transverse i insert the right-step rectangle
$$+e_i,\quad f e_j,\quad -e_i,\quad -f e_j,\qquad f=\operatorname{center}_5(-n x_i).$$
Here the centered residue lies between −2 and 2 and x is the point before the rectangle. On the outward j leg one can recover its original $x_i$ by subtracting one from the current coordinate. On the return leg the coordinate is restored. Thus each j leg can be split into two globally synchronized layers, moving or staying according to the same transverse coordinate throughout that leg. Every layer is bijective. Two such six-layer rectangles plus the two-layer direct right power implement the desired left action exactly. The zero word simply idles for all fourteen layers. The GPU tests use **this** formula, specified before simulation. [bounds.py](bounds.py) verifies 1,875 choices of axis, power and residue, every intermediate layer and the final action.

### Sharper kinematic bounds

One can route faster than this formula. A breadth-first search from the identity gives the following shortest distances to the right displacement required by the left action. These counts are over the 25 transverse residue classes.

| Power magnitude | Distances and class counts | Worst single path | Lower bound including congestion | Constructed simultaneous depth |
|---|---|---|---|---|
| 1 | 1×1, 3×4, 5×8, 7×12 | 7 | 9 | 9 |
| 2 | 2×1, 4×8, 6×16 | 6 | 9 | 10 |

Thus the unit depth is sharp in this control model. For a double power there remains a one-layer gap. In particular, at most ten layers are sufficient uniformly by padding. These schedules are kinematic certificates only. Their behavior during nonlinear evolution is not inferred from the fourteen-layer simulations.

**Lower bound.** Assign integer weights $w(t,y,z)$ at intermediate times to transverse residue classes, now writing y,z for the two transverse visible coordinates. All 25 classes have the same population. If the schedule is bijective at every layer, its total weight divided by that population is exactly the sum of all weights, chosen to be zero. For each starting class, independently minimize its accumulated weight over all paths of length eight that reach the prescribed left-shifted endpoint. This relaxation allows arbitrary collisions. The sum of the resulting minima is **+1** for a unit and **+8400** for a double power, contradicting the zero total. Shorter schedules could be padded with idle layers and are excluded as well.

The independent minima need only the two transverse starting residues. The central starting label cancels, and translating the starting position along the target axis adds a connection term proportional to the final transverse displacement, which is zero. Eight steps cannot cause a winding on the 150-site torus. The argument does not require the schedule itself to respect any translation or rotation symmetry. [verify_bounds.py](verify_bounds.py) checks the integers in witness.json (`witness.json`) and dual28.json (`dual28.json`) by exact dynamic programming on the actual lifted coordinates, independent of the search algorithm. [witness.py](witness.py) and [dual.py](dual.py) search for weights using subgradients and linear optimization. Only the verified integer inequalities constitute the proof.

**Upper bound.** Enumerate admissible microscopic paths and retain one representative of each transverse itinerary per initial class. Solve an exact-cover problem for all class-time slots, using quarter-turn symmetry to reduce the search. A solution permutes all 25 transverse classes at every layer. The displacements along the target axis and in the counter may differ among classes, but each is a translation on its corresponding fiber. Therefore the schedule is bijective on the full graph, and current transverse class plus the step number suffices to select the outgoing edge. No label history is needed. The tables in symmetric.json (`symmetric.json`) and double10.json (`double10.json`) use digits 0 through 6 for stay, −X, +X, −Y, +Y, −W, +W respectively, with X as the target axis. Reverse order and negate directions for a negative power. All axes, signs, endpoints and layer occupancy are checked on replay. The other symmetry-restricted searches do not prove impossibility for the unrestricted graph.

**Hardware qualification.** On a fully occupied lattice with one register per vertex and disjoint edge swaps only, a different lower bound applies. Each swap has zero net signed displacement. A translation by n along a length-150 axis would move every label by n in the covering coordinates unless some path has length at least $150-|n|$. The zero-net-displacement condition forbids a shorter schedule. A synchronous directed permutation instead permits a second channel at each site. It can be implemented by swapping the source channel with the spare channel at its destination and then swapping the two channels on site. Counting these substeps changes the clock budget. Neither model handles the propagation of the instructions from a localized source.

The finite-support chord permutation in R56 is also distinct. Its longest direct transfer in a ball of radius R covers coordinate distance $2R$ in the ball chart. A route following that chord requires at least $2R/.2$ microscopic steps. On the ambient torus an alternate path may be shorter. In particular an ordinary cut or graph-distance bound must be used if exterior detours are allowed. The global left controller avoids such seam jumps by coordinating the entire lattice.

## Why a finite-rate controller can still be wrong

If every layer is composed instantaneously before the next free update, the net action commutes with the entire field equation. With positive delay, the partial product P of the routing layers changes the effective generator in the moving frame to $P^{-1}LP$. The on-site force is permutation-equivariant. Each conditional step also commutes with the long fifth powers because its control depends only on residues modulo five and the long powers are central. The nearest stencil generally changes. For nearest coefficient κ the induced Euclidean operator norm difference is bounded by $12\kappa$ from the six unitary neighbor maps; the diagonal terms cancel. This is a bound on generator mismatch, not a bound on a final readout after prolonged amplification.

With a finite number of layers, fixed physical endpoint and bounded trajectory, the finite-dimensional clipped force is locally Lipschitz. At fixed total free evolution time the moving-frame perturbation tends to zero with total active time by variation of constants or a Grönwall bound. This ensures a sufficiently fast finite controller exists whenever the instantaneous detector and transport inequalities have strict slack. It does not give a practical threshold. In the actual finite-step comparison one also has to align the pilot time grid. A faster control clock may be far beyond the speed of the field modes.

## Prospective experiment

See the [original protocol](preregister.md) and [faster secondary design](faster.md). At t=10 launch the first of twelve directed powers in the three ordered planes and start subsequent powers every three units. Use the mixed-harmonic real field, side length 30, 421,875,000 scalars per slice, spacing .2 and v=.35. Use the left-action sign convention of R56. Each control layer permutes both the real field and its centered velocity. Velocity Verlet advances the original equation between layers, with a shorter timestep only in the route windows. At rate K an active layer takes $.2/K$. The maximum allowed axial signal speed of the controller is K in these units; the neutral long-wavelength speed is about 1.005. At K=1 the active window lasts 2.8 out of each three units. At K=14 it lasts .2. At K=70 it lasts .04, with the entire first .2 step finely integrated in the primary trial. The separate K=350 check uses a .008 active window and one subsequent free .192 step. K=70 was also repeated with this shorter-work integration rule and a .16 remainder. Every operand pair receives the same number of time slots and the same pilot within its rate group.

Read at fixed t=60 using the aggregate correlations of [R56](../../round56/leftgate/report.md), never the answer-dependent waveform diagnostic. The temporal estimate uses the normalized cosine to choose absolute magnitude and the signed field–velocity cross term to choose the sign. The other estimate uses an oriented unit pilot. The joint test requires every temporal answer correct and each arm to retain over half its tag power and over a quarter of launch power in the predicted radius-six sphere, with unwrapped displacement error at most 2.1, and relative non-neutral waveform discrepancy below .1 from the expected shifted pilot. These are relative, coherent, pilot-based measurements. No result here implies a signed readout from a single neutral aggregate.

### Broadcast, locality and elapsed time

The route depth is counted **after** every active site knows which power to apply. If a new exponent originates at one visible site, global control at all sites is a further causal requirement. On the 150³ torus, a site half a period away in each coordinate has visible Manhattan distance 225. A nearest-link broadcast needs at least 225 layers to reach it. Dissemination in a three-unit slot would already require speed at least 15 in these units. This is independent of the counter routing cost and may overlap it if the protocol allows. The simulation assumes prearranged commands. It supplies no local broadcast mechanism. Moreover, the field update itself includes length-one long hops every .2 time units. The long-wavelength wave speed is not an exact front-velocity limit of that discrete evolution.

## Primary outcomes

| Motion | Control rate | Cases | Temporal hits | Oriented hits | Transported | Shape <10% | Worst shape error |
|---|---|---|---|---|---|---|---|
| X | Instantaneous | 25 | 25 | 25 | 25 | 25 | <2e−8 |
| X | 1 | 25 | 1 | 1 | 25 | 1 | 2.047 |
| X | 14 | 25 | 23 | 25 | 25 | 1 | .6874 |
| Body diagonal | 14 | 5 | 5 | 5 | 5 | 0 | .5952 |
| X stress set | 70 | 6 | 6 | 6 | 6 | 1 | .1471 |

Instantaneous action uses five equivalent preparations. The finite rates evolve each listed case independently. The six-case stress set comprises $(1,b)$ for each b and $(−2,−2)$. At rate one only the idle input (0,0) decoded correctly. At rate fourteen the temporal receiver missed (−2,−2) and (2,2). The oriented receiver succeeded even though most signals were more than 10% away from the ideal tag. All receivers were fixed in advance. The largest sampled fractional changes of tag power relative to the pilot among X trials at rates 1, 14 and 70 were 1.796, .3214 and .1004 respectively. The largest final neutral discrepancies in initial tag norms were 74.70, 5.58 and .992. These latter ratios involve a small tag and concern the whole box.

The smaller absolute errors with faster routing are consistent with the moving-frame estimate, although 70 uses a smaller trial set. In particular the packet can continue to move in every case while the intended relative waveform is badly distorted.

## Faster finite-rate controls

At K=350 all 25 X trials and all five body-diagonal trials passed both signed readouts, both arms' transport requirements and the 10% criterion. Worst discrepancies from the expected shifted pilot were 3.029% in X and 2.585% in diagonal motion. The largest sampled deviations of relative total tag power were 2.208% and 1.881%, respectively. The maximum neutral discrepancies in initial tag norms were .224 and .177. Repeating the six K=70 cases using the single-step remainder changed the four-channel observation vectors by Euclidean distance at most .000737, preserved all six signed answers and still gave just one fidelity pass.

This demonstrates accurate finite-rate action for the tested fast controller, with its explicit timing and global instructions. It does not show that the wave itself can execute the gate at its own speed. In particular the K=1 failure is for the specified itinerary and clock. A different order could alter the accumulated error.

## Reproduce

Run `python3 run.py` and `python3 faster.py` in this directory to replay all scoring and check all lower- and upper-bound certificates using only the Python standard library. `python3 bounds.py` also saves the separate distance table. Primary records are in samples.txt (`samples.txt`) with the R56 archive schema, except the fourth column is the controller rate, with zero denoting instantaneous composition. The secondary archive (`fast.txt`) uses the same format. At each recorded base tick readout precedes any gate starting precisely at that tick. Final readout at t=60 is after all powers.

For trajectory regeneration on the authorized host, use `python3 gpu.py` then `python3 faster.py --launch`. Both use CUDA double precision on device 3 and an isolated temporary directory. The simulation caches a pilot for each axis and rate, shared across operands. A peak of 20 field arrays requires roughly 67.5 GB plus overhead. The larger simulation acts directly on 125 internal sites per visible site.

[Sparse path enumeration](search.py), [quarter-turn search](symmetric.py), [half-turn search](halfturn.py), [time-reversal pairing](reversal.py) and [palindromic search](palindrome.py) are exploratory generators. A separate optional [SAT search](schedule_search.py) using python-sat and a limit of 800,000 conflicts returned no determination for double displacement at depth nine. That package is not required to verify the reported results. No unsuccessful restricted search is used as an unrestricted impossibility argument.
