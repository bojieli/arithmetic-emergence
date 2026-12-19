# Delayed products via the commuting left action

## Why exchanging left and right matters

The spatial and central coordinates of the [R54 packet](../../round54/vector/report.md) have the group law

$$(x,z)(y,w)=(x+y,z+w+3x\times y),$$

where visible coordinates wrap modulo 150, counters modulo 5, and $3=2^{-1}\bmod5$. Right steps define the spatial differences of the original field. Multiplication on the left by $(a e_i,0)$ moves x by the same visible amount as a right step but **reverses** the central increment. A controller must therefore implement a different concrete operation. Left and right multiplications commute by associativity. The sitewise nonlinear force commutes with all permutations. Consequently applying any left word to both leapfrog samples commutes with free evolution for arbitrary integer delays between powers. This remains exact with the nearest twisted terms enabled.

Apply left powers in time order $X^a,Y^b,X^{-a},Y^{-b}$. In a left action the accumulated group element has its factors in reverse order. The central displacement is $-ab$ times the oriented plane normal. Repeating the same pair in the YW, WX and XY planes gives $-ab(1,1,1)$. With right powers the sign is positive, but the intervening free evolution does not generally commute, as shown in [R55](../../round55/vectorread/report.md). The left action therefore allows exact time separation of the two inputs if one has access to the full symmetry. The identity comes from the externally implemented action and does not imply an autonomous multiplier.

## Fixed data, detector and decision rule

The [prospective design](preregister.md) uses the same moving mixed-harmonic real field, full $150^3\times125$ graph, timestep .2, speed .35 and matched operand-free pilot as R55. The 12 directed powers occur at 10, 13, …, 43, including zero exponents. Both live slices of the signal are permuted at a gate. Intermediate motion is freely evolved with the original graph, and there is no gate on the pilot. All readout is at t=60 within a radius-six sphere about the prescribed position, independent of the operands.

Let $U=(u,p)$ and $V=(v,q)$ be pilot and signal field/velocity pairs after subtracting the internal means. Write $S$ for the common positive unit central shift. Terminal readouts are aggregate inner products

$$C_j=\langle S^j U,V\rangle/(\|U\|\|V\|),\qquad J=(\langle u,q\rangle-\langle p,v\rangle)/(\|U\|\|V\|).$$

The primary decoder uses only $C_0$ and $sJ$ with $s=-1$ for left and $+1$ for right. It chooses the closest of $\cos(2\pi k/5)$ for k=0,1,2 by $C_0$, then applies the sign of $sJ$. The sign convention is fixed by the operation and nominal temporal handedness. A reversed sign and the two-channel transmitter-pilot method using $(C_0,C_s)$ are controls. This measurement requires coherent pilot alignment. An unreferenced neutral detector has no way to see a purely central shift.

For evaluation **only**, compute the shape discrepancy $\|V-S^{sab}U\|/\|U\|$ using all five archived pilot correlations. The true label is excluded from prediction. Near exact equality the squared-norm formula can lose precision through cancellation. A joint pass requires every temporal prediction correct, shape discrepancy below .1 in all trials, and both arms satisfying the R55 transport criteria. Those require more than 50% of final tag power in the aperture, absolute aperture power over 25% of the initial global tag power, and Euclidean displacement error at most 2.1 from the prescribed 21. Centroids are unwrapped from circular moments. All 25 ordered signed inputs are covered for X motion. Global left uses five actual permutations by exact equivalence. The body-diagonal holdout tests a=1 and each of the five b values.

## Restricting the controller

At each gate, round the nominal moving center to the nearest visible grid site. In a ball of radius R, fix all transverse coordinates and cyclically translate the axial chord $[-h,h]$ by the desired power a. Here h is the integer half length of that chord. For axial index i the displacement is

$$d=((i+h+a)\bmod(2h+1))-h-i.$$

Use the actual d for the left counter update. Outside the ball the gate is the identity. The map is bijective since each chord translation is bijective and the conditional counter update is a translation. All exterior amplitudes and phases are retained. Disturbances can propagate across the boundary throughout subsequent free evolution. The gate has long jumps at chord ends and is not a finite-speed local mechanism.

| Radius | Visible sites moved per nonzero power | Share of box | Seam crossings for a unit power | Largest jump in unwrapped ball |
|---|---|---|---|---|
| Global | 3,375,000 | 100% | 0 | .4 |
| 4 | 33,389 | .9893% | 1,245 | 8 |
| 8 | 267,749 | 7.9333% | 5,013 | 16 |
| 12 | 904,077 | 26.7875% | 11,277 | 24 |

Counts exclude one-site chords, which are fixed. Multiply by 125 internal sites and two time slices for scalar routing volume. Multiply seam crossings by the absolute exponent. The diameter entries use the chord coordinates. On the periodic box shortest torus distances can be shorter. These logical counts do not describe GPU bandwidth, as the implementation streams the full arrays.

### Exact localization obstruction

Any nonidentity permutation confined to a slab with more than ten consecutive fixed layers outside it fails to commute exactly with the R52 spatial stencil. Choose a moved vertex v with minimal x after unwrapping the slab. Its neighbor u five steps earlier is fixed, and among all stencil neighbors of u only v is moved. Applying the commutator of the permutation and the stencil to a unit delta at u produces the difference of two orthogonal deltas, of norm $\sqrt2$. The argument applies to any such finite-support permutation, not just these chords. It rules out uniform operator-level symmetry. It permits very accurate **state-dependent** action when the affected boundary carries little wave power.

### A lower bound on routing distance

Suppose an arbitrary bijection translates every site within a ball of radius r by a positive integer n along X and is identity outside radius R, in unwrapped lattice units. Assume the same extent bound on all counter sheets. The forward crossing count at the cut $x=0$ is at least

$$\sum_{j=1-n}^0 D(r^2-j^2),$$

where D counts lattice points of a transverse disk of the specified squared radius, zero when negative. Bijection requires at least as many reverse crossings. For a maximum axial displacement d the number of available reverse sources outside the core and inside the supported region is at most

$$\sum_{j=1}^d [D(R^2-j^2)-D(r^2-j^2)].$$

Both counts acquire the same multiplicity of 125. [audit.py](audit.py) evaluates the inequality. For a two-step translation in the radius-6 core with support radius 8, at least three microsteps of maximum axial displacement are needed. For radius-10 core in support radius 12, at least five are needed. For a one-step translation reaching to within a single microscopic layer of the support boundary, the radius 4, 8 and 12 examples require at least 10, 20 and 30 microsteps respectively. Distances here are measured in the chosen ball chart. This is a necessary routing cost, not an optimal implementation proof.

## Results

The [radius-10 trial](followup.md) was specified after seeing the radius-8 result and preliminary radius-12 diagnostics. It is a descriptive midpoint. Radius 10 moves 523,285 visible sites, 15.50% of the box per nonzero power, with 7,825 unit-power crossings and a longest unwrapped jump of 20.

| X motion, 25 cases | Temporal hits | Routed pilot hits | Both transported | Shape <10% | Worst shape error | Worst neutral error in initial tag norms |
|---|---|---|---|---|---|---|
| Global left | 25 | 25 | 25 | 25 | numerical zero | <3e−13 |
| Left radius 4 | 10 | 7 | 1 | 1 | 129.1% | 506.5 |
| Left radius 8 | 25 | 25 | 25 | 5 | 15.42% | 69.56 |
| Left radius 10, follow-up | 25 | 25 | 25 | 25 | 5.02% | 13.76 |
| Left radius 12 | 25 | 25 | 25 | 25 | 4.45% | 2.86 |
| Global right | 5 | 4 | 25 | 1 | 211.2% | .01284 |

The neutral error is the whole-box norm of the difference between the internal means of the two arms, at the final sample, divided by the initial global non-neutral norm. This normalizes to a small tag. A controller can pass the tag criterion while disturbing the neutral carrier by many tag units. It should not be called an undisturbed whole-field operation. For the X trials the largest sampled departure of the global tag-power ratio from one was below $1.5\times10^{-14}$ for global left and was 1.455, .07016, .002392 and .001679 for radii 4, 8, 10 and 12. Reversing the orientation sign in the temporal decoder recovered only 9/25 at radii 8 and above and in the global left trial.

The diagonal holdout (five cases) gave 5/5 temporal labels and all transport checks for global left and radii 8, 10 and 12. Maximum shape discrepancies were numerical zero, 14.24%, 2.92% and 1.02% respectively. Radius 8 met the shape rule in only one case. Radius 4 gave 3/5 labels and no joint transport pass. This is a finite sample of radii, with no monotonicity theorem.

**Interpretation.** Global left actions are exactly protected, unlike the staggered right control. State-dependent approximations can recover labels and even the specified aperture waveform at finite support. They use a spatially coordinated controller with rapid long transfers at the seam. Neither resource is supplied by the original nonlinear dynamics.

## Reproduce

Run `python3 run.py`, `python3 audit.py` and `python3 followup.py` from this directory. These verify the archive, global commutations, local displacement bounds and chord permutations without a GPU. To regenerate the time series on the authorized host use `python3 gpu.py` and `python3 followup.py --launch`. The CUDA program caches eight frames with three pilot slices and uses separate live arrays. The peak allocation is about 105 GB before system overhead. The source and archive are self-contained. [build.py](build.py) is an optional provenance generator illustrating changes from R55. A preliminary launch was stopped during the global control before any local cases so a nonnegative modulo guard could be widened for large chord jumps. All retained data use the corrected guard. The isolated audit checks the bound.

The 34 archive columns are axis, a, b, mode (−1 right, 0 global left, positive radius), time, two whole-box tag powers, two aperture powers, scalar and antisymmetric correlations, two unit-oriented pilot correlations, field-only cross and two powers, squared visible mean difference, six pilot and six signal circular moment components, two neutral powers, pilot correlations at shifts 2 and 3 and a reserved zero. Correlations in the raw archive are unnormalized sums. results.json (`results.json`) and midpoint.json (`midpoint.json`) include trial-level outputs.
