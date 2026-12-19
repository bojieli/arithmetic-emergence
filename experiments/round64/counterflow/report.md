# Counterflow in a second field restores one-edge routing support

With a switch of radius 12, both a copied and an initially empty auxiliary field allowed one-edge routing in seven axial and five diagonal trials each. A copied auxiliary could cost dramatically more work. Keeping the original couplings gave zero product recoveries on either receiver in all 14 axial controls.

## What changes

The [R63 exercise](../../round63/localgate/report.md) had an external switch that could be confined to a moving ball. It either routed globally or allowed long jumps across the boundary. Here a second real field supplies local return capacity. Both have the same microscopic graph, normalization, nonlinear force, initial time and numerical update. They evolve independently between interventions. A third, untouched-by-routing reference field is still required at detection. The second field is either prepared identically to the signal, doubling the launch energy, or initially zero. A zero launch still requires storage and coupling for 421,875,000 positions and just as many velocities, 6.75 GB at double precision. There is no dynamical creation of the controller or the operands.

Use the [frozen design](preregister.md), the twelve R63 left powers starting at t=10, the same speed .35, the same readout at t=60 and the same left sign convention. An activated pulse disables .25 nearest coupling for ten ticks on all internal edges of its moving support in each field. The unswitched controls retain both ordinary and fifth-power bonds, with exactly the same external exchange interventions. All simulations use the fixed .2 step. The counter-harmonic detector takes only the signal and reference. It has no access to the ancillary field or operand labels.

## Why compensating flow is needed

Consider a single permutation layer supported on a ball of radius $R<75$ cells of the 150-cell torus. A move is either idle or traverses one nearest edge. Split the ball at the plane between central axial coordinates 0 and 1. The number crossing in each direction must be equal by bijectivity. No other outlet is available. The third stage of the certified +2 schedule moves 16 of 25 transverse residue columns forward and none backward. To match this stage throughout an inner ball of radius r, let $D_r$ be transverse columns with $1+y^2+z^2≤r^2$. Let $F_r$ be the number of mandated forward sends there per internal multiplicity. A necessary condition is

$$|D_R|-|D_r|\;≥\;F_r.$$

Every reverse send needs a distinct source on the 1-side of the cut. Sources within $D_r$ already have their prescribed moves, none reverse. The common factor of 125 cancels. For a growing nonwrapping box the area asymptotic gives $R/r≥\sqrt{1+16/25}+o(1)$. [audit.py](audit.py) checks all 25 residue phases. A six-unit core (30 cells) has 2,809 ports and 1,784–1,801 compulsory forward sends. The support must have radius at least 39 cells (7.8 units) for integer radii. An eight-unit core requires 52 cells (10.4 units). For 60 cells the unwrapped capacity requirement is already beyond the assumed nonwrapping support. This is a bound for a specified intermediate layer with one lane. Other schedules and other physical implementations may differ.

## Exact local completion

Let P be the prescribed layer and B the active ball with every internal state included. First exchange signal at x with auxiliary at Px whenever both points are in B. These transpositions are disjoint across the two lanes because P is injective. Then exchange the two lanes at every site of B. The composite sends the signal forward along P on each included link and the auxiliary backward along its inverse. If an outgoing edge is missing, the signal stays at x and becomes auxiliary. A missing incoming edge similarly reflects auxiliary into signal. Outside B both lanes remain in place. The number of reflections in each direction agrees. No directed move exceeds one nearest edge. The construction assumes simultaneous reverse traffic and an on-site exchange within the same .2 tick. It does not bound the propagation speed of the fifth-power wave stencil or include time to distribute the commands.

The independent integer audit (`audit.json`) verifies 360 such layer permutations on a wrapping small box using explicit lane labels and additive counter differences. It checks that all internal edges carry exactly the forward and reverse maps, all cut transfers are on-site and all exterior values remain unchanged. This is an exact algebraic check. Reflected values are free to re-enter the signal later and long bonds can transport disturbance inward. Fidelity on a finite packet requires the separate dynamic test.

## Scoring and resource accounting

As in R63 use the cosine and signed field–velocity pairing after subtracting each visible site's internal means. The second detector uses the cosine and the correlation with the pilot shifted by one negative unit. For transport each arm's tag centroid must be within 2.1 units of expected displacement, with more than half of present tag power and one quarter of initial tag power in the radius-six aperture. Joint success adds temporal label correctness and less than .1 relative shifted waveform error. A strong result also requires sampled combined energy residual below .01 in every case.

Combined Hamiltonian, switch work and route work are computed by summing the two lanes at each event before taking absolute changes. The sum includes kinetic, onsite and symmetric positive edge forms as in R63. The two permutations together conserve total onsite and velocity terms exactly in exact arithmetic. Gradient terms may change. Net and gross quantities per initial combined energy and gross intervention work per initial signal energy are archived separately. They omit the common pilot and hardware cost. The physical bond fraction is measured within one field and the active switch is replicated across fields. A lane reflect or move count in the archive stands for 125 counter copies, each with both position and velocity. These counts describe commanded operations, independent of field amplitude.

## Bulk energy diagnostic

After observing a large gross switching cost for the copied auxiliary in the first cases, I checked the reverse-lane algebra independently. Let $P_1,\dots,P_d$ be the layers of a directed power in temporal order. In the bulk the signal sees $P_d\cdots P_1$. The second field sees $P_d^{-1}\cdots P_1^{-1}$, whereas the inverse of the signal endpoint would be $P_1^{-1}\cdots P_d^{-1}$. These need not coincide.

[bulk.py](bulk.py) explicitly inverts every layer's transverse lookup and counts agreement with the inverse left power on all 25 transverse residues. The count is 25 for each unit power and **one** for each double power. All remaining 24 positions in each double differ even in visible coordinates. Since the routing directions depend only on transverse residues and right increments are additive in counter coordinates, visible mismatches persist across all axial positions and counter origins. At the sole agreeing double residue the axial-only path has the correct central displacement there for all axial coordinates. The all-unit result extends to arbitrary axial coordinates because the net transverse displacement is zero, eliminating axial-origin dependence from the accumulated central increments.

This test concerns whole-space bulk permutations. In the switched time interval they commute with the pure long-step stencil. Restoring nearest coupling can therefore expose a highly rearranged auxiliary field even when the signal has completed a symmetry. A vacuum companion stays zero in the ideal bulk limit. Finite supports reintroduce boundary effects on both lanes. The algebra identifies a mechanism for the observed auxiliary cost but does not infer a quantitative energy jump from a residue count.

## Observations

Axis, R, auxiliary | N | Temporal | Pilot | Transport | Faithful | Strong | Max error | Min aperture | Gross % | Residual % | Temporal radius % | Pilot bound %
---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:
X 12 copy | 7 | 7 | 7 | 7 | 7 | 7 | 0.0114 | 0.8919 | 185 | 0.3527 | 0.8019 | 17.27
X 12 zero | 7 | 7 | 7 | 7 | 7 | 7 | 0.01049 | 0.8922 | 2.63 | 0.2319 | 0.8067 | 17.27
X 12 copy fixed | 7 | 0 | 0 | 7 | 0 | 0 | 2.051 | 0.7075 | 43.35 | 0.6065 | 0 | 0
X 12 zero fixed | 7 | 0 | 0 | 7 | 0 | 0 | 2.05 | 0.7142 | 14.69 | 0.3526 | 0 | 0
X 8 copy | 7 | 7 | 7 | 7 | 7 | 7 | 0.05644 | 0.88 | 182.8 | 0.4336 | 0.2276 | 17.19
X 8 zero | 7 | 6 | 7 | 7 | 7 | 6 | 0.07423 | 0.8747 | 11.26 | 0.5207 | 0 | 17.2
D 12 copy | 5 | 5 | 5 | 5 | 5 | 5 | 0.002315 | 0.9119 | 116.1 | 0.2555 | 0.8231 | 17.28
D 12 zero | 5 | 5 | 5 | 5 | 5 | 5 | 0.002113 | 0.912 | 2.622 | 0.2036 | 0.8213 | 17.28

“Fixed” means the original couplings remain unchanged throughout the commanded routing. Other rows use the local switch. X and D denote axial and body-diagonal motion. Gross percentages are maxima of combined absolute intervention work divided by initial signal energy. Residual percentages use combined initial energy. Decision radii use the post-measurement signal-only analysis of [R63](../../round63/localgate/report.md) with fixed pilot. Zero indicates a group with at least one wrong label.

* **A silent lane can suffice.** At radius 12 in X all seven switched cases passed for both preparations. The zero-initialized companion gave at most 1.05% waveform discrepancy while allowing one-edge exchanges throughout, compared with 1.083% for the R63 long-return boundary. The latter had no auxiliary field. Full switching with global routing in R63 had effectively zero waveform error. No controlled comparison equates these resource sets.
* **A coherent copy can be expensive.** In the switched radius-12 X case $(−2,−2)$ gross intervention work with a copied auxiliary reached about 185% of the signal's initial energy. The auxiliary ended with about 119.4% of that initial signal energy. Unit-only cases used about 5.24% gross, consistent with the bulk inverse check. The empty auxiliary kept gross work to about 2.63% or less throughout this group. Gross work counts opposing jumps separately. It is neither the net injection nor a thermodynamic lower bound.
* **A smaller radius exposes instability of the temporal sign.** For switched radius eight X, the copied auxiliary preserved all seven temporal labels. The initially empty companion missed $(1,2)$, predicting three instead of two even though relative error was 6.54%. The handedness channel was +.01749 when a negative sign was needed. All seven shifted-pilot predictions were correct. R63 first-return routing also missed $(1,2)$ here.
* **The auxiliary by itself does not rescue the field law.** Keeping nearest coupling active gave no correct temporal predictions among the seven X pairs under either auxiliary preparation. All passed the transport thresholds. This is evidence against the chosen controller without switching, consistent with the seven single-lane failures in R63. It cannot exclude other controllers.

## Reproduction

From this directory use Python 3 with the standard library.

```sh
python3 run.py
python3 audit.py
python3 bulk.py
python3 margins.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

[run.py](run.py) reads samples.txt (`samples.txt`), checks the frozen file hashes and recomputes results.json (`results.json`). Mode has magnitude 8 or 12 for switched tests, 112 for constant coupling. Positive denotes an initial copy and negative denotes an initially empty companion. The first 34 fields use the R63 observable layout. Then come six combined energy quantities as in R63, the number of missing forward sends, two reserved zeros, the number of moving included forward sends, initial energies for both lanes, current energies for both and signal-only signed switch, signed route, absolute switch and absolute route work. Each missing or moving forward send represents two lane events and 125 internal copies.

The standalone [wave.cu](wave.cu) contains all kernels. A new authorized run via [gpu.py](gpu.py) needs the SSH alias cloudml, its GPU 3 with over 88,000 MiB free and the CUDA SM90 toolchain. It replaces the aggregate archive on success. Full fields are not retained. Numerical results are for a particular finite periodic box and fixed integration schedule. The exact permutation proof has broader validity than the observed recovery rates.
