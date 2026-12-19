# Local bond switching on the moving arithmetic packet

At switch radius eight, global routing recovered all seven axial products while changing 7.785% of nearest bonds per pulse. Restricting routing to the same ball by skipping exterior visits missed one temporal sign and required jumps of up to 74 cells in one tick.

## What the experiment controls

The [protocol](preregister.md) compares the same 66 preselected trials in ten groups. Every trial uses a real field at 150³ visible sites times 125 internal states, a reference pilot and a signal. Cases are deterministic checks, including repeated labels with different command sequences. The sample does not define a probability of success for unseen operands.

Let $x$ be visible site coordinates modulo 150 and $z$ the internal vector modulo five. A microscopic right step $T_j$ adds $e_j$ to $x$ and $3 x × e_j$ to $z$. A fifth power is a pure displacement. Use one positive edge per axis for the incidence matrices $B$ and $B_5$ of these two graphs. The spatial force is

$$ L_K u=-B^T K B u - B_5^T B_5 u.$$

Normally $K=.25 I$. During each pulse we set $K_e=0$ on edges with **both** endpoints inside the prescribed ball. Crossing edges retain .25 in both directions. Thus the spatial operator remains symmetric and negative semidefinite. For comparison, removing rows inside the ball would leave a nonzero summed force on an indicator of the ball, equal to the cut size times .25. The [integer audit](audit.py) checks the incidence identity on a smaller wrapping box and the 360 induced permutations at three radii.

The onsite term is $u(-1+.1\log\max(u^2,10^{-100}))$. As in [R60](../../round60/slowgate/report.md), velocity Verlet uses step .2 and the visible lattice spacing is .2. The initial oscillator solves $f''=f(.1\log f^2-1.3)$ with initial value one and zero velocity. Three equal tagged harmonics with coefficient $.004/\sqrt{3}$ use the magnetic ground-state cells checked in [gpu.py](gpu.py). The common boosted Gaussian envelope has nominal speed .35. [wave.cu](wave.cu) initializes both arms identically, disables the same bonds in both and routes the signal only.

At t=10,13,…,43, the controller starts a directed power, with ten ticks of switching per power including idle ticks. Each slot uses a ball centered on the nearest grid site to the nominal location at its start. The first nine or ten ticks implement each nonzero power according to the [checked paths](routes.py). The three rectangles in YW, WX and XY apply exponents $a,b,-a,-b$ in each plane. In time order left multiplication gives the desired final counter displacement $-ab(1,1,1)$.

### Why the global control succeeds

Every intermediate routing layer commutes with pure fifth-power steps because the direction choices and counter increments are five-periodic. All layers commute with the onsite term. Hence the globally switched system commutes with each layer during its active interval, even for the discretized update. Each completed power is a left translation, which also commutes with the restored right steps. The terminal signal must be the corresponding shift of the pilot. A finite switch no longer protects the exterior nearest bonds. A finite routing support can also break fifth-power commutation at the boundary.

For the secondary controls, follow each routing permutation from every interior point until the next interior point. This deletes exterior visits from finite cycles and gives an exact permutation inside, extended by identity outside. The projected transverse residues permute 25 states. After one projected cycle the visible net translation repeats, so 150 such cycles suffice to restore visible position. The first return therefore takes at most 3750 original steps. The implemented jump takes one tick, including when the shortest visible path would be far longer. A torus Manhattan distance divided by .2 lower-bounds the required speed if transfers had to travel along microscopic edges. The recorded number of skipped-path steps need not be a shortest path.

## Detection and energy accounting

The receiver uses the radius-six aperture at t=60 around nominal displacement 21. Remove the internal mean separately at each visible site. For the resulting pilot $(u,p)$ and signal $(v,w)$ use normalized pairings $C=(u·v+p·w)/D$ and $J=(u·w-p·v)/D$ with $D$ the product of the two phase-space norms. The closest cosine of $2πk/5$, $k=0,1,2$, gives magnitude, and the sign of $-J$ sets the left-handed product. A second receiver replaces J by correlation with the pilot displaced by minus one in each counter, fitting the two correlations to the five ideal cosine pairs. Each receiver requires matched internal registration. The temporal receiver also requires a sign convention. The product enters only scoring and ideal-shift waveform comparison.

Joint success requires correct temporal decoding plus all transport and waveform thresholds in the [protocol](preregister.md). The transport condition uses both arms, more than 50% of contemporaneous and 25% of initial tag power in the aperture, and at most 2.1 displacement error from unwrapped circular centroids. The norm of the discrepancy from the ideal shifted pilot must be less than 10% of pilot norm there. Tag amplification is allowed.

Energy measurements on the signal use twice the usual Hamiltonian with volume weight $h^3/125$. The terms are velocity squared, $u^2(1.1-.1\log\max(u^2,10^{-100}))$, and the two positive spatial forms. The log cutoff changes the primitive by at most $2.7×10^{-97}$ in total. At each mask change measure the energy difference at fixed state, exactly the change in the weighted nearest quadratic form. At each route measure the jump at fixed mask. The onsite and velocity sums are permutation invariant. Report gross work as the sum of absolute jumps of total energy, which can miss cancellation between sites. The energy balance residual deducts signed changes of both kinds. Its sampled peak is a finite-step diagnostic, with no implication of continuum convergence or a bound on waveform error. Pilot production, measurement and external instruction distribution are additional resources outside this budget.

### Additional sensitivity analysis

The [margin calculation](margins.py) varies only the measured non-neutral signal in the aperture with the pilot fixed. It was added after viewing several groups. Let $\theta=\arccos C$. The nearest angular threshold $\theta_b$ comes from the midpoint of adjacent ideal cosines. Distance to this circular cone relative to the signal norm is $\sin|\theta-\theta_b|$ by orthogonal projection. For a nonzero decoded magnitude the handedness boundary is a hyperplane with unit normal equal to the normalized pilot rotated by a quarter turn in phase space. Its relative distance is exactly $|J|$. Taking the smaller distance gives the temporal label's stability radius. Crossing either boundary changes the decision, apart from ties.

For the shifted-pilot receiver the two-row measurement on normalized signals has operator norm at most $\sqrt{2}$. A relative perturbation below $d<1$ changes a normalized vector by at most $2d$ by the triangle inequality. Divide the shortest distance from the two measured correlations to a prototype bisector by $2\sqrt{2}$ to obtain a sufficient relative noise radius. Each group gets a zero guarantee if a label is already wrong. These are post-measurement perturbations, with no noise during evolution.

## Outcomes

Group | N | Temporal | Pilot | Transport | Faithful | Joint | Max error | Min aperture | Gross switch % | Gross routing % | Residual % | Max jump
---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:
X all | 7 | 7 | 7 | 7 | 7 | 7 | 1.776e-08 | 0.8923 | 2.621 | 1.59e-11 | 0.2317 | 0
X none | 7 | 0 | 0 | 7 | 0 | 0 | 2.049 | 0.7136 | 0 | 14.55 | 0.3336 | 0
X 4 global | 7 | 4 | 7 | 7 | 0 | 0 | 0.5027 | 0.767 | 3.111 | 5.934 | 0.2707 | 0
X 4 local | 7 | 3 | 5 | 2 | 0 | 0 | 0.955 | 0.1973 | 25.61 | 51.87 | 3.01 | 8
X 8 global | 7 | 7 | 7 | 7 | 7 | 7 | 0.01686 | 0.8911 | 2.632 | 0.1145 | 0.2337 | 0
X 8 local | 7 | 6 | 7 | 7 | 7 | 6 | 0.06447 | 0.8769 | 3.337 | 1.41 | 0.2722 | 14.8
X 12 global | 7 | 7 | 7 | 7 | 7 | 7 | 0.005412 | 0.8924 | 2.62 | 0.0007854 | 0.2317 | 0
X 12 local | 7 | 7 | 7 | 7 | 7 | 7 | 0.01083 | 0.8922 | 2.621 | 0.001952 | 0.2317 | 14.8
D 12 global | 5 | 5 | 5 | 5 | 5 | 5 | 0.001039 | 0.912 | 2.615 | 7.427e-05 | 0.2036 | 0
D 12 local | 5 | 5 | 5 | 5 | 5 | 5 | 0.002223 | 0.912 | 2.618 | 0.003567 | 0.2036 | 14.8

X indicates axial motion and D the body-diagonal holdout. Each numbered row identifies the radius of the switch, followed by the routing support. The all and none controls both use global routing. Energy columns show group maxima relative to initial signal energy. Max jump records only the visible Manhattan length of seam returns in physical units, with zero for cases having no seams. Ordinary routing moves by at most .2. The complete intervention costs and signed work are in results.json (`results.json`).

* **Switching can be spatially restricted on these trajectories.** In X, radii 4, 8 and 12 disable 0.9524%, 7.7848% and 26.4533% of microscopic bonds per pulse. Their integrated edge-time fractions are .3810%, 3.1139% and 10.5813% over t=0 to 60. With global routing, radius eight preserves all seven signed labels and keeps relative error under 1.7%. The gross switch work is still about 2.63% of initial signal energy, close to the full switch's 2.62%. The high-intensity region contains much of the nearest gradient energy. Fewer altered edges therefore need not mean proportionately lower work.
* **Transport alone misses failures.** Without switching every X pair passed the centroid and power thresholds, but none of the seven temporal labels was correct. At radius four with global routing all seven shifted-pilot decisions were correct, yet no waveform met tolerance. Large deformation and correct classification can coexist.
* **A waveform can pass while the sign fails.** For restricted routing at radius eight and $(a,b)=(1,2)$ in X, $C=-.8096$ identifies the correct magnitude. But $J=+.001156$ gives residue three instead of two. The shifted-pilot receiver identified all seven labels. With global routing at radius eight the temporal group radius for measured signal perturbation was .674% and the shifted-pilot lower bound was 17.25%. A shared internal reference contains information which a measurement averaging away relative registration would lose.
* **Local support can hide a speed cost.** X radius 12 first-return routing reduced the maximum moved visible-site count, summed across layers, from 379,080,000 to 101,226,594. Each site carries 125 position/velocity pairs. There were up to 1,268,214 seam returns. The largest required visible jump was 14.8 in .2 time units, a 74-fold lower bound on maximum transfer speed relative to one-edge sends. The largest return along the original cycles used 150 steps. This intervention cannot be called one-edge routing.

## Reproduction

Run from this folder with Python 3 and its standard library.

```sh
python3 run.py
python3 margins.py
python3 audit.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

The archived summaries are sufficient for detector and energy replay. Each whitespace-separated row in samples.txt (`samples.txt`) contains axis, operands, mode, time, 29 aggregate observables from the CUDA observe kernel and ten quantities for energy and routing. The final ten are initial and current signal energy, switching signed and absolute work, routing signed and absolute work, seam count, maximum orbit return, maximum visible seam distance in cells and moved visible sites. Motion uses trigonometric moments sampled at t=0,10,20,30,40,43,50,60. The reported peak residual is the maximum over these samples.

For new dynamics, [gpu.py](gpu.py) sends the standalone [wave.cu](wave.cu) and direction table to an authorized cloudml SSH host, restricts execution to GPU index 3 with more than 84,000 MiB free and compiles using CUDA for SM90. Running it replaces the aggregate archive on success. GPU recomputation can differ in trailing digits. The archive does not contain the full field. The CPU audit checks exact structure independently and the globally switched comparator provides a dynamic identity check. The finite time, box, packet, programmed activation, timing and discrete operand set limit the inference.
