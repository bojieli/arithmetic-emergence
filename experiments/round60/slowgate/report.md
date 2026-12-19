# Does shortening the route rescue a slow arithmetic gate?

## Question and frozen comparison

The [R57 routing experiment](../../round57/causal/report.md) implemented left translations by fourteen synchronized layers of microscopic edge moves. Its unit-speed controller preserved the moving tag but lost the product in all nontrivial X trials. Here the [primary design](preregister.md) replaces those paths by shorter, quarter-turn symmetric schedules selected by an exact-cover calculation without any dynamic scores. Two further studies separately change the available control resources.

Use the same vector-counter graph and log field. Visible coordinates wrap modulo 150, counter coordinates modulo five. The field has physical spacing .2, unit paired differences at five-step stride and .25 at unit stride, and a local force $u(-1+.1\log\max(u^2,10^{-100}))$. The launch is the nominal boosted oscillator with three equal first-harmonic tags of R54 at speed .35. At t=10 and every three units thereafter through t=43 a directed power is started. Three oriented rectangles in successive coordinate planes give twelve powers. The ideal endpoint is the central shift by $-ab(1,1,1)$ because the controller implements left multiplication in time order.

Each layer permits one simultaneous directed microscopic send and receive, with a buffer, or an idle step. One layer takes .2, so the maximum visible routing speed is one. This rate is unrelated to the information distribution cost of preprogramming the exponents or the wider stencil of the field. All cases have the same launch, command slots and readout time. The global instructions are supplied externally.

### Two orders with the same endpoints

* The direct circuit uses the R57 depth-nine unit schedule (`symmetric.json`) and depth-ten double schedule (`double10.json`), padding with idle time. Nine is optimal for the unit and a lower bound for the double. Negative exponents invert the path. The axis of the instruction selects a cyclic rotation of the lookup table.
* For the second order, let $I(x,z)=(-x,z)$, the grid inversion with an axial counter. Since $(-x)\times(-y)=x\times y$, I is an automorphism of the vector-counter graph. Conjugate the inverse circuit by I. This restores the intended left power while changing the path order. There is no instantaneous physical inversion. [routes.py](routes.py) derives the equivalent local direction table by relabeling the instruction.

Both circuits preserve every independently checked intermediate permutation. Activating a transmission at each of these layers is different from applying the final symmetry instantaneously. The equal-time control collapses all layers of each directed power into a single operation and uses one representative per resulting displacement.

## Why reversing the order cannot generally cancel the leading error

Let L denote the spatial stencil. Consider a permutation Q moving each vertex by zero or one microscopic edge. Since the two hopping strengths are distinct, commuting with L would require Q to preserve the microscopic adjacency relation. The nearest graph has neither triangles nor four-cycles. Any reduced visible square leaves a nonzero counter displacement. If Q moves x to its neighbor y, then each of the other five neighbors z of x must map to a common neighbor of y and z. It cannot remain at z because there are no triangles. The only common neighbor is x, since a second one would create a four-cycle. This contradicts injectivity. Hence **the identity is the only exact one-layer symmetry** in this model.

There is a stronger statement for a sequence of nontrivial layers. At each free interval use the moving coordinates defined by the cumulative routing permutation Pᵢ. The sitewise force commutes with each Pᵢ. The kinetic stencil becomes $L_i=P_i^{-1}LP_i$. If the intervals shrink with fixed relative durations $w_i>0$ summing to one, the leading velocity discrepancy from an ideal instantaneous symmetry is proportional to $(\sum_iw_iL_i-L)u$ for the incoming field u. Since conjugation by a permutation preserves Frobenius norm,

$$\left\langle L,L-\sum_i w_i L_i\right\rangle_F
=\tfrac12\sum_i w_i\|L_i-L\|_F^2.$$

This quantity is strictly positive when any partial permutation fails to commute. In particular the first moving layer with positive dwell time prevents cancellation for all initial fields. The conclusion concerns the first-order generator as the interval scale goes to zero. It does not exclude a particular packet, a special final time, added controls, or successful label recovery despite waveform error.

The spatial counts in [defect.py](defect.py) enumerate every visible residue triple at one counter origin. All other central labels are translates, and the lookup patterns are five-periodic. With N the number of vertices, the sum over layers of $\|L_i-L\|_F^2/(2N)$ is 2.600 for unit powers and 2.870 for double powers in both new orders. The R57 formulas give 3.225 and 3.500. The timing of broken edges changes while the total defect of the two shorter orders agrees. No fifth-power edge is broken in any trial. These are kinematic counts, independent of the field integrator.

## Detector and thresholds

At t=60 the reference pilot and signal are compared inside the prescribed radius-six moving aperture. Both arms have had their local internal means removed. As in [R56](../../round56/leftgate/report.md), the temporal receiver uses normalized real correlation for magnitude and the negative field–velocity antisymmetric pairing for the left sign. The routed receiver uses correlation to the pilot and its negative unit central shift. These are coherent measurements requiring internal registration and a common temporal orientation. The sign convention is fixed once. The actual product enters evaluation only.

A transport pass requires each arm to retain over half its tag power and over one quarter of launch tag power in the aperture, with unwrapped centroid within 2.1 units of the prescribed displacement 21. The waveform test requires the norm discrepancy to the ideal shifted pilot to be below 10% of pilot tag norm in the aperture. A joint pass also requires every temporal prediction to be correct. The archived margins bound perturbation to the **chosen decision**, which can itself be incorrect. They refer to the nearest angular decision boundaries for the temporal receiver and half the nearest-template distance gap for the routed pilot.

## Main result

| Motion | Schedule | Temporal hits | Oriented hits | Transported | Shape <10% | Worst shape error |
|---|---|---|---|---|---|---|
| X | Collapsed | 25/25 | 25/25 | 25/25 | 25/25 | <2e−8 |
| X | R57 fourteen | 1/25 | 1/25 | 25/25 | 1/25 | 2.047 |
| X | Short direct | 1/25 | 1/25 | 25/25 | 1/25 | 2.049 |
| X | Short reversed | 1/25 | 1/25 | 25/25 | 1/25 | 2.023 |
| Body diagonal | Short direct | 0/5 | 0/5 | 5/5 | 0/5 | 1.966 |
| Body diagonal | Short reversed | 0/5 | 0/5 | 5/5 | 0/5 | 1.976 |

Only X input (0,0) succeeds at unit routing speed. The two short orders agree in all 25 X predictions for each receiver, though their four-channel observation vectors differ by up to .0763 in Euclidean distance. Relative to the fourteen-layer baseline, 12 temporal predictions and 13 oriented predictions changed. The alterations changed which wrong labels appeared. Accuracy stayed low. The smallest channel decision margins for X direct and reversed orders were .0583 and .0559 for the temporal receiver and .0760 and .0645 for the oriented receiver, respectively. This failure is larger than numerical tie-breaking uncertainty.

## Two separate interventions

These change the physical control resources. Their success would not reverse the failure of the original fixed-coupling schedule.

### Synchronized velocity echo

The [echo design](echo.md) applies one spatial routing layer per .2, then two .1 free steps interleaved with reversals of every velocity in the signal and matched pilot. Write $F_h$ for velocity Verlet and $R(u,v)=(u,-v)$. The identity $R F_h R=F_h^{-1}$ gives $R F_h R F_h=I$. Thus each processing window advances the router while pausing the field clock. The ten-layer slots use twenty velocity reversals apiece including idle layers. Twelve slots cost 24 elapsed time units. After each complete power the left symmetry commutes with the remaining free evolution.

This is an externally synchronized local state intervention. Momentum reversal alone is anti-symplectic, since $R^*\sum_i du_i\wedge dv_i=-\sum_i du_i\wedge dv_i$. An autonomous Hamiltonian flow on those same canonical variables cannot supply a single reversal. Reversal instructions at .1 intervals are an extra temporal resource. They do not move information more than one routing edge per .2.

### Switching microscopic coupling

The [switch design](switch.md) preserves flow throughout the routing windows while changing the nearest coefficient only. During each ten-tick window set it to zero. Every intermediate layer commutes with the long hops and sitewise force, so the fields remain exactly related by the intended permutation during the matched evolution. At the end of the slot the completed left power commutes with the restored nearest term. This works with either order and arbitrary amplitudes. The statement predicts **relative fidelity to the switched pilot**. It does not require that pilot to follow the original trajectory or even to have a usable temporal sign. The switch is applied to both arms on a fixed clock, including every idle instruction. We also test a one-percent residual nearest coefficient (.0025).

Changing a hopping coefficient supplies or removes energy. As an auxiliary diagnostic chosen before the switched trajectories, [work_kernel.cu](work_kernel.cu) computes every jump in twice the Hamiltonian on the signal,
$$\Delta(2H)=\Delta\kappa\,(h^3/125)\sum_{v}\sum_{j=1}^3 |u(T_j v)-u(v)|^2,$$
where the sum is over all graph vertices v and three positive unit directions j. The reported fractions divide by the initial doubled Hamiltonian. They quantify the net and absolute sum of switching work, excluding numerical integration drift and any change caused by the routing permutations themselves. With zero residual coupling, the active permutation layers preserve the instantaneous Hamiltonian. Positive residual coupling removes that guarantee.

### Echo outcomes

At nominal v=.35 the five active-label representatives passed both signed readouts at t=60. Yet just 2.12% of tag power lay at the planned aperture and the position error was 9.019. Waiting until t=84 restored both the expected label and the expected position within the stated tolerance. The aperture fraction was 91.22% and the displacement error 1.164. This is exactly the latency anticipated from the 24 units of processing time.

To compensate without moving the deadline, a separate trial set nominal launch speed to $7/12=.35\times60/36$. At t=60 the aperture share rose to 86.61% and all labels decoded. The displacement error remained 3.237, above the maximum 2.1. The nominal continuum boost is not an exact control of the discrete packet's speed. A fixed multiplier .9999 on each of the 240 velocity reversals in a separate (−2,−2) stress case kept the relative error below .00053 in the reported windows without curing the timing failures.

### Coupling-switch outcomes

| Active nearest coefficient | Motion | Joint successes | Minimum aperture fraction | Worst tag discrepancy | Minimum nonzero magnitude of J |
|---|---|---|---|---|---|
| 0 | X | 7/7 | .8923 | <2e−8 | .00823 |
| 0 | Body diagonal | 5/5 | .9120 | <2e−8 | .00827 |
| .0025 | X | 7/7 | .8928 | .0204 | .00198 |

Both receivers were correct on all tested pairs, including (−2,−2) and (−2,0) in the X sets. The switched X pilot's tag centroid was 1.36 units from target and the diagonal pilot's was .90 units from target in the zero-residual case. The net X switching work was −.0530% of initial energy, while the sum of the absolute jumps was 2.621%. The corresponding diagonal fractions were −.0264% and 2.615%. A small net work budget can conceal appreciable periodic exchange.

There is an important cost in reliability. With zero active nearest coefficient, the global X tag power at t=60 grew to 67.15 times its initial value. For (1,−2), the *unnormalized* antisymmetric aperture pairing changed from about .000380 in the collapsed fixed-coupling control to .000362. Its normalization by the increased tag norm product reduced the **dimensionless** sign margin from .525 to .00823. The small positive residual made the worst margin still smaller. This experiment tests noiseless relative readout at a fixed endpoint. It does not establish a reliable clock, stable long-time energy partition or a practical actuator.

**Conclusion.** Shortening the route and reversing its order did not solve the fixed-dynamics problem at unit link speed. Either pausing the field by an extra reversal operation or selectively suppressing the noncommuting generator provides a distinct way to protect the algebra. The latter met the fixed deadline for the tested cases without changing the spatial routing speed. It uses an imposed time-dependent Hamiltonian. These interventions are examples of what extra resources suffice, not proofs of minimal resources or emergent arithmetic in the uncontrolled field.

## Reproduce

Run `python3 run.py`, `python3 defect.py`, `python3 echo.py` and `python3 switch.py` in this directory. All analysis uses only Python's standard library and local data. baseline57.json (`baseline57.json`) is a frozen copy of the R57 summary. The three protocol digests and the static schedules are checked during replay. The archive format is the 34-column [R56 layout](../../round56/leftgate/report.md), with the fourth field denoting the scenario. In the primary series, 0 collapses layers, 1 uses direct and 2 alternate order. In the echo series, 11 and 12 denote standard and faster launches, 21 and 22 their imperfect reversals. The switch series uses 31 for zero and 32 for residual nearest strength. combined.txt (`combined.txt`) includes three additional columns for initial doubled Hamiltonian and cumulative net and absolute switch work. work.txt (`work.txt`) retains the terminal summaries.

Only for field regeneration on the authorized cloudml host, run `python3 gpu.py`, `python3 echo.py --launch` and `python3 switch.py --launch` with device 3 available. Each launcher compiles the included CUDA source in a temporary directory. The secondary scripts modify the operation schedule or the coupling and [work.py](work.py) adds the switch-work measurements. Cached pilot and working arrays require up to about 81 GB in decimal units. The comparisons are deterministic, with repeated predictions over symmetry-related cases identified above.
