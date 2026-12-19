# Calibrating a wave after reconstructing event order

Complete event adjacency determines a family of spatial directions. To assign numerical couplings to those directions we additionally measure the six neighbors of one impulse at its first tick. The test holds out a second source and predicts its full wave record.

## What the observer receives

The four runs combine $p=6,12$ and shuffle seeds 231, 733 on a periodic base of lengths $(12,12,12)$. The center has period p. The order decoder sees four ranks of randomly identified events with edges to the next self and six neighbors. It recovers ranks, matched sites, a signed frame and p. This event graph is supplied separately. In particular, the wave used below has a two-step memory and no same-site term at the first tick. Its first frame alone would not supply the persistence edges.

Assume a spatially homogeneous symmetric weighted adjacency B, a known recurrence, calibrated amplitude and registration of wave readings to the recovered sites. The hidden simulator gives weights 1, 3, 2 to both signs of X, Y, W respectively. For a unit point source at site s it records integer-scaled fields
$$
a_0=2\delta_s,\qquad a_1=Ba_0/2,\qquad
a_{t+1}=Ba_t-36a_{t-1}.
$$
Thus $a_t=2\cdot6^t T_t(B/12)\delta_s$. At tick one the six readings are exactly the weights in the recovered frame. The predictor implements each integer weight by repeated neighbor entries. The hidden simulator multiplies by the weights in its own labeling. One randomly selected different source per run tests the prediction over ticks 0 through 16.

## Why a single return is insufficient

Interchanging horizontal weights 1 and 3 leaves the source return unchanged. The map $(x,y,w,z)\mapsto(y,x,w,xy-z)$ fixes the origin and exchanges the two horizontal generators. It is well defined here because p divides 12. The two weighted operators are therefore conjugate, giving identical origin returns at every tick. The script checks the first 17 returns and confirms that exactly four registered first-tick neighbor responses differ. Registering the neighbors distinguishes which spatial links carry which strength. Absolute names and signs still depend on the frame.

## Checks

| Period | Sites per run | First arrivals by tick 16 per run | Calibrated mismatches per run | Uniform mismatches per run |
|---|---:|---:|---:|---:|
| 6 | 10,368 | 10,326 | 0 | 41,412 |
| 12 | 20,736 | 20,652 | 0 | 76,752 |

Over the four runs, **0 of 1,057,536 site-tick entries** differed after calibration. Weight 2 on every edge, preserving total weight 12, gave **236,328 mismatches**. The comparison includes initial and zero entries. All 61,956 first arrivals among 62,208 site instances agreed with breadth-first distance, with no signal by tick 16 beyond that ball. At distance d the first possible term uses d spatial steps, with positive shortest-path contributions and no lower-degree cancellation. The order decoder also checked 10,000 signed rectangles. These deterministic comparisons share both parameters and observations.

A final control excites every member of the recovered central orbit with the same amplitude 2. This field is constant along the center and remains so under B. The resulting return at one member is identical across the four runs through tick 16, whereas the point-source returns for the two periods first differ at tick 10. The orbit calculation uses the inferred graph, and the total launch amplitude grows with p. This control concerns a specified excitation and readout.

Run python3 run.py here with the sibling order directory present. The output is results.json. These simulations assume exact readings, a trusted homogeneous wave law and complete event data. They test transfer to a different source within the same network. They do not infer that law from the causal order alone.
