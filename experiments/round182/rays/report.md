# The pulse front tilts inward at finite lattice spacing

A neutral wave crossing the center of the R150 source arrived later near the axis than at larger offsets. The measured slope implies an inward normal to the pulse front on either side. A second readout using the pulse gradients gives the same sign. Both measurements concern the same scalar waveform. Neither tracks a localized ray.

## Distinguishing slowing from tilt

Place a plane sender at W=−20 and record in disks of radius 2 centered at transverse offset b on each side of the source. For each detector take the difference of the positive and negative sender histories, divided by twice the launch amplitude and the known four-step modulation. Comparing it with a vacuum realization gives the amplitude-orthogonal timing displacement δ(b,W) in R150. Two derivatives were measured separately, with spatial increments ±2.

    ℓ = ∂_W δ,      θ = c ∂_b δ.

Positive ℓ means excess travel time per unit distance. For b>0, negative θ means a wavefront normal tilted toward the central axis. This relation uses the leading perturbation to the vacuum arrival surface W/c. The independent gradient estimate uses ∫u_t u_b dt / ∫u_t u_W dt after subtracting the vacuum ratio. It is sensitive to waveform changes and to the detector's derivative stencil. It is not an exact energy-flux calculation.

## Primary measurements

At N800 with pulse width 3 and W=20, the X-axis disk centers gave the following results. Delays and excess slownesses are in units of 10⁻⁶ of simulation time and simulation time per unit length. Angles are in microradians.

* At b=8 the delay was 4.744 and ℓ=.0564. The timing angle was −.0530, the gradient ratio −.0604 and the geometric prediction −.0801.
* At b=16 the delay was 4.127 and ℓ=.0619. The timing angle was −.0977, the gradient ratio −.1115 and the geometric prediction −.1098.
* At b=24 the delay was 3.274 and ℓ=.0618. The timing angle was −.1099, the gradient ratio −.1252 and the geometric prediction −.0983.

The geometric calculation uses the prescribed long-wave weak-field coupling and a Gaussian retarded source model. Each sign was predicted in advance. All six primary combinations of axis and offset met the 40% tolerance on delay, angle and excess slowness. The largest discrepancy was near the axis, where the excess slowness was about 36% below prediction. The gradient ratios exceeded the magnitude of the timing angles by about 14%. In a uniform positive bias, the same width gave excess slowness .1043 and vanishing transverse tilt.

## Controls and scope

At every tested width and both axes the delays at b=8,16,24 increased along W=8,14,20,26,32. The transverse angle at b=8 changed from −.0643 at width 2 to −.0348 at width 4 on the X axis. The uniform controls gave zero transverse angle. Opposite offsets agreed to within 1.5×10⁻¹⁰ in relative inversion-odd timing residual. Width changes test the profile dependence of the result. The broadest pulse at b=8 would miss the 40% agreement threshold used for width 3.

For the width-3 delay, angle, excess slowness and gradient ratio at W=20, changing N800 to N1000 changed these measurements by less than 1.5×10⁻⁸ fractionally, and N600 by at most .392%. Reversing γ changed the measurements by less than 2.6×10⁻⁸ fractionally. Halving the charged source amplitude reproduced a quarter response within .932%.

The sign, amplitude scaling and volume checks support a finite-grid effect. R186 predicts that the direct speed mechanism weakens quadratically as the spacing decreases. R196 instead predicts a much smaller continuum matter-mediated waveform whose timing slope even changes sign with offset. The full three-dimensional spacing comparison is a separate test.

Run `sh replay.sh` here. The score-only subset uses `python3 round182/rays/portable.py` and requires portable.sha256 plus all paths it lists relative to the repository root. GPU acquisition in a separate copy uses `sh launch.sh KEY` with each key from config.py.
