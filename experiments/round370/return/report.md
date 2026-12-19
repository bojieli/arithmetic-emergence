# Why the same shell concentrated differently in different boxes

The outer boundary strongly altered measured core energy, even when the energy budget closed accurately. Changing how the spherical mean propagates across that boundary largely removed the discrepancy. The same change did not make either of the two original stronger shells meet the persistence criterion on the tested grids.

## A reference without a nearby reflecting surface

We retained the [R369 hollow profile](../../round369/shell/report.md) with three times the nominal action, dt=.25 and first harmonic at rest. We removed the exterior damping and held no sites fixed on the periodic 720³ grid with five labels per site. The signal from the nearest periodic copy would have to travel at least 640 sites to the ball of radius 16. We used times through 600. This is a reference at a larger volume, not a proof of causal isolation. The linear vacuum group speed is at most one but there are exponentially small tails and a time-dependent nonlinear medium.

For fixed exteriors the first central mean-field disagreement above .001 occurred at times 146, 210, 326 and 428 for N=230,290,400,500. At N=400 and 500 with periodic boundaries the corresponding times were 394 and 496. This size dependence is consistent with delayed contamination by the outgoing field. The detailed return includes both the damping layer and the outer condition. A smaller step alone failed to correct the original effect.

## Numerical boundary experiment

A spherical long-wave solution in three dimensions outside its source satisfies r q(r,t)=F(t−r). We measure the spherical average of rq around radius N/2−40 during each run. We continue that history outward at unit speed, prescribing it beyond N/2−16 and damping toward its velocity within the intervening outer 20 sites. The [implementation](design.md) does not read the reference solution. The interior equations are unchanged. The boundary assumes a three-dimensional radiating scalar, inapplicable as evidence for emergent dimension, and ignores higher angular structure and outgoing matter. We estimate boundary work from centered changes of prescribed displacement and the potential derivative, as well as the signed work of damping. Energy plus that correction stayed within .03% of its initial value for the spherical runs.

![The large reference and the outgoing-wave comparison](boundary.svg)

For the [declared comparison](protocol.md), RMS errors over times 300–600 are measured relative to the 720 grid using the same time samples without alignment. Core energy is divided by initial total energy.

| Side | Central scalar, fixed → continued | Core fraction, fixed → continued | Core error reduction |
|---|---:|---:|---:|
| 290 | .11807 → .00844 | .12446 → .001666 | 74.7× |
| 400 | .04946 → .00140 | .05684 → .000880 | 64.6× |

Both criteria passed. For N=500 the continued core error was .000199. At N=230 it was .01925. A small exterior buffer remains a problem even with the improved boundary. The difference between whole-grid energy accounting and local accuracy is important. Small global error does not rule out spurious returning waves.

## The original late window

Over 600–800, the spherical boundary gave mean core fractions 16.72%,17.88%,17.27%,17.37% at N=230,290,400,500. At N=290 halving the time step gave 17.82%. All are below the prospectively chosen 20% minimum mean. The stronger shell with four times nominal action averaged 25.53% and 25.25% at N=290 and 400, but dipped to 2.98% and 4.12%. Both miss the 10% minimum instantaneous fraction. The original results remain in R369. This later comparison was motivated by their sensitivity and has no 720 reference past time 600. A separate [940 reference check](big.md) was launched for this window.

## Reproduction

Run bash check.sh to score records on cloudml and redraw the figure. See primary scores (`results.txt`) and late scores (`late.txt`). Each trajectory has the same 31 columns as R369. The original pinned runs were copied unchanged. With an appropriate GPU allocation and updated deadline in submit.sh, pass host, device, solver and cases. The periodic solver is sim with period_400, period_500, period_720. The radial solver uses radial_230, radial_290, radial_400, radial_500. fine and strong are copies using run arguments fine_290, strong_290, strong_400. The CUDA kernels are identical across those three solvers. make.py generates radial.cu from sim.cu.

For the 940 launch a first attempt stopped before producing measurements because a periodic neighbor stride product still used a signed 32-bit integer. The revised big.cu and giant.cu widen that product and flat offsets to 64 bits. N≤720 does not exceed the earlier signed index range.

## Direct late-window check at N=940

Both independent, undamped periodic launches completed through time 800. The grid contained 830,584,000 spatial sites with five labels. No boundary prescription used the estimated spherical solution. At the vacuum limiting group speed, the nearest initial image would reach the edge of the 16-site ball only around time 860. This is a scale check, not strict causal isolation.

For action multiple three, the 720 and 940 runs differed by at most 8.2 × 10⁻⁹ of the initial energy in the central ball through time 600. At times 600–800 the direct 940 mean was 17.3097%, the minimum 12.5484% and maximum 21.1587%. The mean failed the 20% criterion. The spherical N=400 and 500 RMS errors over the full late trajectory were .00244 and .00106, passing the .01 targets. At N=290 the mean was close but the RMS error reached .02014. The fixed boundary gave errors of .04429 and .05483 for N=400 and 500.

For action multiple four, the 940 mean was 25.4451%, with a minimum of 3.8561% and maximum of 39.0167%. The minimum failed the 10% criterion. The N=400 spherical RMS error was .00531. Maximum energy drift over the undamped runs was .0160% and .0190% respectively. A missed criterion through 800 does not exclude subsequent capture or structures outside the central ball.

Run bash validate.sh for the late validation (`validation.txt`). The first scoring attempt expected the original N=290 record to stop at 800; its archive actually extends through 1600. The scorer now selects the first 401 samples, matching the common interval exactly. No trajectories changed.
