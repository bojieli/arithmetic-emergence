# A phase gradient moves a confined packet, but speed alone misses its clock rate

**All ten moving preparations in the original nonlinear panel remained concentrated over about two binding times. Only four met the 1% speed-to-rate criterion.** All six moving linear controls met that rate criterion, but all six dispersed. The two properties can be separated in this model.

## Launch and readout

The three-dimensional simulation evolves a real field and momentum at every site, with five internal labels. The initial field uses a localized radial profile and its scalar tail. The internal rotation supplies a phase to read as a clock. To launch motion we added a phase gradient k along W. Neither contraction nor a velocity was prescribed. [The methods](methods.md) give the full rule.

We measured the first moment of a positive action proxy for the first internal harmonic, then computed the second moment about that center. Motion required displacement greater than half the initial size R with the expected velocity sign. Confinement required at least half of the initial action in the moving ball of radius 2R and RMS radius less than twice the initial value. These are finite-time criteria. Action in this harmonic is not exactly conserved.

For the clock, a Gaussian aperture followed the measured center. We fitted the phase and position separately on the second half of each run. The reference rate came from a stationary packet with the same preparation and numerical settings. The comparison speed is one, the long-wave scalar propagation speed in vacuum. The [protocol](protocol.md) required the moving-to-rest ratio to agree within 1% relative with $\sqrt{1-v^2}$.

![Displacement, concentration and phase-rate ratios](motion.png)

## Same gradient, different speeds

For R=20 and k=0.15 the nonlinear packet traveled 61.83 sites by time 246. It retained 96.0% of the launch action in the moving ball. Its RMS radius was 76.4% of the initial radius. The fitted speed changed from 0.266 in the first half to 0.234 in the second. The measured late clock ratio was 0.93392. The speed formula gave 0.97231. In other words, the observed slowdown was 6.61% where the speed predicted 2.77%.

With nonlinear interactions removed, the same initial gradient produced a late speed of 0.361 and a similar clock ratio of 0.93304. This time the speed formula gave 0.93242. Only 43.0% of the original action remained in the moving ball, and the RMS radius grew by a factor of 2.43. This dispersed field is a phase reference, not a long-lived particle.

For R=16 and k=0.15 the nonlinear packet traveled 36.89 sites by time 160 and retained 91.7% in the moving ball. Its late speed of 0.220 gave a predicted ratio of 0.97549 against the measured 0.93638. At both sizes the speed-based error was about 2% at k=0.10 and 4% at 0.15. The smaller gradients 0.03 and 0.06 passed the 1% rate threshold. Their absolute rate shifts are small, so passing that threshold does not imply comparable accuracy in the slowdown.

## What the controls exclude

* Reversing k=0.10 reversed the displacement. The two opposite displacements summed to less than 0.095 sites in magnitude. Late rates differed by less than 0.00014 in ratio units. The forward-weighted nonlinear spatial term means exact reflection symmetry was not assumed.
* Increasing each side by 100 sites changed the nonlinear speeds by at most 0.000077 and ratios by at most 0.000164. Halving the time step changed the rates by at most 0.000026. Double precision changed them by less than four billionths. The original R368 zero-gradient readouts matched exactly at 11 archived sample times in each size.
* In the moving nonlinear baseline, the late energy-centroid speed differed from the action-centroid speed by at most 0.00125. The point phase ratio differed from the aperture ratio by at most 0.00586, and removing the launch gradient within the aperture changed the ratio by at most 0.00169. These choices do not account for the large discrepancy at k=0.15.
* Removing the initial scalar still allowed confinement here. At k=0.15 the speed-based discrepancy was about 3.74%. Changing the initial momentum quadrature to use the free dispersion increased it to 4.60–4.74%. Both controls use separately matched rest runs.

The primary nonlinear aperture stayed at least 27 sites inside damping onset, and the dissipated energy fraction was at most 0.513%. The energy plus measured loss varied by no more than 0.0213% of initial energy. In the free R=20 fastest case the moving ball reached within 0.007 sites of damping onset. That case warrants a larger-volume comparison. The [extended panel](../persistence/protocol.md) includes this check. [The local diagnostic study](../diagnostic/protocol.md) tests whether scalar and shape information helps explain the rate.

The initial profile is prepared, the motion is not exactly uniform and only one internal phase was tested. These measurements support mobile, localized field configurations over the tested duration. They leave the origin and universality of relativistic clocks open.

[Replay and archived measurements](replay.md)
