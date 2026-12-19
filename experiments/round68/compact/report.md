# Packing return traffic into fewer exterior sites

Across 24 switched large-core trials, packing preserved all strong passes and saved 24.141% of axial and 25.038% of diagonal sends. Gross regional work fell in 23 of those trials, waveform error in only eight. Both smaller-core and constant-coupling groups still had zero strong passes.

[The frozen protocol](preregister.md) repeats every R65 trial with a change only to the one-edge permutation outside the central cube. This tests whether extra exterior activity is necessary to carry the signed product on the prescribed moving packet. No second propagating field participates in routing. Detection still uses a separately evolved pilot with aligned internal states.

## Two elementary reductions

Use [R65 coordinates](../../round65/rings/report.md) with instructed axis u. At fixed w and side $s=±1$, write transverse coordinate $v=sd$, with $0≤d≤R$ and zero assigned to the positive side. The original circuit used one rectangle per axial command of direction $±1$ on column d. Its opposite edge had transverse distance $2R+1-d$ from the centerline. Transverse cycles remain wholly unchanged in this comparison.

1. Scan d from the center outward. Whenever adjacent available axial columns point in opposite directions, join them by a single rectangle with turns at $u=±(R+1)$. The transverse connections cover just one microscopic edge. This realizes both commanded columns throughout the cube.
2. For unpaired axial columns, rank them from the outside inward starting at one. At rank j assign return distance $B=R+j$ and axial half-length $A=B+I$, where $I=1$ when this half-row contains any paired rectangle and zero otherwise.

Each unpaired perimeter is nested strictly outside all unpaired perimeters of lower rank. Paired turns are strictly closer to the core along u than unpaired turns. Within that span the rectangles share no columns. Negative and positive sides are separate and the unchanged transverse cycles avoid every axial column in the core. As in R65, each rectangular cycle implements simultaneous directed one-edge sends using the original right-step counter update. The graph has one visible send and receive per moving site and no skipped path.

### A deterministic resource bound

An old perimeter contains $6(2R+1-d)-2d$ sites. A pair at d and d+1 formerly used $24R+4-16d$ sites, at least $8R+20$, and now uses $4R+6$. For an unpaired column $B≤2R+1-d$, since rank cannot exceed the number of columns at or outside d. Its new perimeter $4A+2(B-d)$ increases by at most four, and only if a pair exists in that half-row. In that case at most $R-1$ unpaired columns remain. Thus even a single pair saves more sends than any possible increases in the same half-row. With no pairs there is no increase. All saved sends are outside the core. The bound concerns total send count. It does not predict energy cost, direction count or maximum radius.

The exact [planner audit](audit.py) extracts the CPU direction-table generator from [wave.cu](wave.cu) and compiles it locally. Independent Python perimeter enumeration checks every byte over both core sizes, every layer and exponent including idle and every transverse residue phase. It checks 56,250,000 bytes, 36,940 rectangles and 4,784 paired rectangles. This implementation uses that many additional static lookup bytes on the GPU. The directions depend only on the gate and center phase. More complicated lookup logic is a control cost even if fewer sends are executed.

## Dynamic comparison

The visible grid has 150³ sites with 125 internal states each. Spacing and tick duration are both .2. The nearest bond strength is .25, the five-step strength one, and the onsite term is $u(-1+.1\log\max(u^2,10^{-100}))$. The prescribed moving center follows nominal speed .35. At each power command a symmetric mask disables the nearest bonds entirely inside a moving ball of physical radius S for ten ticks. S=0 retains the original dynamics between route layers. R is a cube half-width in cells. All launch settings, twelve left powers, and the [R65 detectors and scoring](../../round65/rings/report.md) are unchanged. The pilot is independent of routing, allowing exact equality checks on its speed and tag gain for each matched trial.

At t=60 transported phases must decode the temporal signed product relative to the pilot. Both arms must keep more than half the tag power and over one quarter of the launch power within radius six, with center error ≤2.1. Strong also requires shifted relative waveform error below .1 and sampled energy residual below 1%. Gross work is the sum over switch and route events of the absolute jumps in the separate core and exterior energies. Each crossing bond contributes half to each side. The static center for each event prevents recentering from appearing as work. The same signal-only budget excludes pilot production and the controller's hardware costs.

## Matched outcomes

Operations and energy logs are excluded from decoder inputs. They can still constitute a side channel for an observer who monitors the controller. In particular, different powers need different schedules and send counts. These trials assess a prescribed receiver at equal readout time. They provide no privacy guarantee against an external observer.

Axis R S | N | Sends saved % | Exterior saved % | Lower work | Lower error | Strong before | Strong now
---|---:|---:|---:|---:|---:|---:|---:
X 36 12 | 7 | 24.141 | 43.295 | 7 | 3 | 7 | 7
X 36 8 | 7 | 24.141 | 43.295 | 6 | 2 | 7 | 7
X 36 0 | 7 | 24.141 | 43.295 | 1 | 4 | 0 | 0
X 24 12 | 7 | 24.095 | 43.376 | 7 | 4 | 0 | 0
D 36 12 | 5 | 25.038 | 44.490 | 5 | 1 | 5 | 5
D 36 8 | 5 | 25.038 | 44.490 | 5 | 2 | 5 | 5

Axis R S | N | Temporal | Pilot | Transport | Strong | Worst error | Pilot speed | Signal speed | Regional % | Exterior route % | Exterior switch % | Residual %
---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:
X 36 12 | 7 | 7 | 7 | 7 | 7 | 0.05928 | 0.32731 | 0.32727–0.32736 | 4.208 | 0.4905 | 0.3903 | 0.2382
X 36 8 | 7 | 7 | 7 | 7 | 7 | 0.05906 | 0.32739 | 0.32742–0.32759 | 3.858 | 0.4929 | 0.04243 | 0.2405
X 36 0 | 7 | 0 | 0 | 7 | 0 | 2.042 | 0.33059 | 0.32127–0.32954 | 15.43 | 1.077 | 0 | 0.3862
X 24 12 | 7 | 4 | 7 | 7 | 0 | 0.4054 | 0.32731 | 0.32534–0.32785 | 23.28 | 6.16 | 6.671 | 0.4009
D 36 12 | 5 | 5 | 5 | 5 | 5 | 0.04563 | 0.33506 | 0.33498–0.33508 | 3.9 | 0.3829 | 0.3207 | 0.2079
D 36 8 | 5 | 5 | 5 | 5 | 5 | 0.04629 | 0.33512 | 0.33504–0.33518 | 3.61 | 0.3969 | 0.02968 | 0.209

## Reading the comparison

The first table reports summed site counts within a group, so a long command contributes more sends than a short one. The savings percentages are ratios of sums. Lower-work and lower-error columns count individual paired trials. The second table reports detector successes and the worst measured work and residuals in each group. Each moved-site count represents 125 coordinate and velocity pairs. Work percentages use initial signal energy. The regional quantity adds the absolute changes of the core and exterior measured at each intervention. Signed changes and group-by-group perturbation radii are in results.json (`results.json`) and margins.json (`margins.json`).

All comparisons are deterministic on one lattice and one integration schedule. The common externally timed switches, encoded input commands and registered detector remain controlled resources. A reduction in commanded sends does not estimate the power needed by a physical switch, and a smaller lookup implementation would require separate validation. Neither geometry provides an autonomous origin of the operation.

## Reproduction

Run from this directory with Python 3 and a local C++17 compiler for the byte-level audit.

```sh
python3 run.py
python3 counts.py
python3 margins.py
python3 compare.py
python3 audit.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

baseline.json (`baseline.json`) is an unmodified copy of R65 results. [compare.py](compare.py) matches on direction, mode and both inputs and verifies equal pilot speed and gain. [counts.py](counts.py) independently predicts every archived send count and extent, using the perimeter formula for the new rectangles and the same transverse cycle enumeration as R65. samples.txt (`samples.txt`) uses the R65 layout in [its report](../../round65/rings/report.md). The archived aggregate stream suffices for CPU score replay. New field trajectories require [gpu.py](gpu.py) on the authorized SSH alias cloudml, its GPU index 3 with over 84,000 MiB free and CUDA SM90 support. It sends the standalone [wave.cu](wave.cu) and local route data and replaces the aggregate archive on success.

### Limits of the improvement

* X at R=36 and S=8 or 12 retains all 14 strong outcomes. Packing removes 24.141% of sends across the seven X inputs at each radius, or 43.295% of exterior sends. No interior movement is removed. The worst shifted waveform discrepancy across these tests rises from 5.83% to 5.93%.
* Gross regional intervention work falls in 13 of these 14 trials. At S=8 with $(−2,−2)$ the moved-site count declines from 93,517,136 to 73,277,500 while the recorded regional gross rises from 3.8302% to 3.8579% of initial energy. This is a counterexample to monotonicity of that diagnostic in the fixed-step simulation. The difference is smaller than the sampled energy residual scale. A claim about continuous-time work would require separate convergence tests.
* The farthest axial coordinate for $(1,−2)$ is still 73 cells from the center at R=36. The construction reduces aggregate traffic while retaining a large spatial envelope. Even a signal confined near the center must coexist with compensating exterior commands.
* Keeping the original nearest coupling gives seven transport passes and zero correct predictions on either receiver. The completion preserves the arithmetic operation in the core only as a permutation statement. Intervening wave dynamics remain consequential.
