# Can a clock reveal the shape of a moving wave?

**Yes, within this model.** Two launches can share the same reported energy, initial velocity and central field while their subsequent local clock rates differ. Turning the whole experiment by 90° preserves the phase when the internal copies are transformed with the spatial coordinates.

![Phase changes for different shapes and orientations](shape.png)

## Why add an ellipse?

[The previous experiment](../../round70/correction/report.md) recovered three parameters of a circular Gaussian from three measured numbers. Here the packet can have different widths along X and Y while it travels along W. We use a square transverse volume so a quarter turn is an exact symmetry of the graph.

The carrier is a common oscillation across five internal copies at each point. A small sinusoidal variation across copies supplies the phase of a second clock, the tag. A separate moving pilot provides the signal copied onto the wave inside radius eight at time 46. We test four rotations of that signal against eight possible readout classes. After writing, we observe the free evolution for 120 units at intervals of 0.2. The [protocol](protocol.md) and [methods](methods.md) give the input, geometry and accuracy requirements.

At nominal circular launch speeds 0.27 and 0.40 we independently prepared elliptical counterparts. Both ellipses have a width ratio of 1.5625. We solved for their overall scale, peak and nominal boost so they reproduced three measurements on the circular launch. These were total neutral field energy, velocity of the energy center over the preceding tick and the interpolated field at that center. Only the last observation is local to the center. The two packets in each pair agree to eight significant digits. Even before rounding, differences were below 1.52 × 10⁻¹² in relative energy, 1.32 × 10⁻¹³ in velocity and 5.89 × 10⁻¹⁵ in the center field.

## A limitation that holds for every three-number forecast

If the reported numbers are identical, a deterministic forecast based only on those numbers must give the same prediction. At any given time, one member of the pair must therefore have an absolute error at least half the separation of their true values. For slope errors normalized by each trajectory's full mean, the corresponding bound divides the separation by the sum of both mean rates.

On a sliding 20-unit fit, some tag rate error must reach at least **0.4457%** in the first group and **0.4692%** in the second. The carrier bounds are 0.2547% and 0.2670%. The same carrier discrepancy occurs in the neutral controls before considering a write. These bounds exceed the 0.1% tolerance. The mean rates over the entire record remain much closer.

We also froze the spatial predictions (`freeze.sha256`) before acquiring the new nonlinear trajectories. The test granted a three-number receiver the correct circular reference for every matching launch in its group. This reference recovered all four written classes at every tick and passed both mean rates in all eight conditions. It passed the fine phase, accumulated clock and local rate criteria in only two of eight. With the complete initial profile and known pilot orientation, evolving the neutral wave and its first variation passed every criterion in all eight. Its largest absolute phase error was 0.02190 rad and its largest local tag rate discrepancy was 0.0234%. Each group includes rotated controls and hence these are correlated deterministic checks.

## What changes under a quarter turn?

Across the two groups the maximum angle difference between circular and elliptical launches reached 0.2703 and 0.3090 rad. Swapping the two widths with the original pilot and detector fixed produced smaller differences of 0.01574 and 0.00706 rad. These are measurable in the simulation but below the fine phase tolerance.

The graph gives a more precise prediction for rotating the entire apparatus. A Y step changes the internal residue r by x modulo five. A quarter turn preserving the links sends
$$
(x,y,r)\mapsto(-y,x,r-xy).
$$
This permutation rotates the carrier, changes the internal phase of the pilot and moves the detector from X to Y. Verification of the link identities covered every transverse site and residue. With these transformations the largest tag phase difference was below 6.1 × 10⁻¹³ rad in either group. The small difference in the fixed-apparatus comparison is consistent with sensitivity to relative orientation.

## What additional local information is useful?

The signed difference of two launch field ratios, taken one physical unit from the origin along X and Y, was zero for circular packets. It was about +0.0434 for one elliptical orientation and −0.0434 for the other. Their average distinguishes the tested circles from ellipses but is insensitive to the swap. In this axis-aligned Gaussian family, the two ratios recover the individual widths to within 3.86 × 10⁻⁸ after rounding the ratios to eight significant digits. The center's initial field derivative also distinguished the circular and elliptical packets but was unchanged by swapping axes.

An invariant scalar measured at a point fixed by a rotation cannot distinguish two exactly rotated neutral packets. Directional measurements can. Even the entire neutral packet does not specify how the external pilot and detector are oriented. The last two controls have identical neutral inputs and different measurement procedures. The evidence concerns this wave rule, these finite-duration phase records and this launch family. It supplies no general inference of spacetime geometry from a clock.

[Independent verification and replay](replay.md)
