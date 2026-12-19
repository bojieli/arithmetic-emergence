# Slow dispersion sustains an approximate point-source field for a finite interval

**At equal initial quadratic energy, the upper branch passed the point-source tests throughout the observed interval. The same packet spread almost identically when its coupling was switched off.** This is evidence for slow dispersion. It supplies no evidence for gravitational self-binding.

![Packet size and gradient accuracy over time](branch.svg)

## Same dynamics, different carrier

R109 found an unforced radial field with a spreading source. We retained its equation, initial background and γ = .001 cubic coupling. We changed the width to 7.5 and compared two stationary carriers. Multiplying a spatial eigenmode by (−1)^(x+y+W) changes its eigenvalue from λ to C−λ because all allowed spatial hops reverse parity. Each carrier used the corresponding temporal Floquet mode. No external drive or neutral disturbance was imposed.

The local curvature of the dispersion relation is β = ∂²ω/∂p² at zero axial momentum. The lower and upper values are approximately +2.1724 and −.2926. For a Gaussian of width s with isotropic quadratic dispersion, the predicted RMS radius ratio is

R(t)/R(0) ≈ √[1 + (βt/s²)²].

At t = 63.8 this gave 2.659 and 1.054. The measured ratios were 2.461 and 1.050. The lower prediction missed the predeclared absolute tolerance .10. The estimate neglects lattice anisotropy, the taper and variation of the Floquet eigenvector across the envelope spectrum. The upper branch has negative curvature. In particular, R107's acceleration analysis does not support interpreting every such excitation as ordinary matter.

## What was matched

We ran separate eight-tick tangent calibrations before measuring either supported field. They used the R107 quadratic energy E₂ and charged spatial difference energy ½ Σ w Lw, each averaged over those eight samples. The common lower amplitude was .075. Matching E₂ required upper amplitude .00924619, while matching spatial energy required .00907548. Both matches held within 10⁻⁶ relative on N700.

The effective source J weights the spatial difference energy by the neutral temporal mode. During the calibration interval it differed by 3.82% between branches at equal E₂, but only .0213% at equal spatial energy. Using all 320 samples through the main endpoint, the respective differences became 7.38% and 3.45%. Matching a starting average does not match subsequent dynamics. The projected source per time-averaged E₂ was .00099895 on the lower branch and .00107444 on the upper one, a 7.56% difference.

## Point prediction and controls

We used R109's independent potential J/(4π c²r) and centered inward difference J/[4π c²(r²−1)]. We measured the neutral difference between γ = .001 and γ = 0 and compared it with the prediction on six axes at radii 24, 28 and 32. Percentages below are RMS relative errors across 18 readings. The time windows contain eight frames each.

* For equal initial total energy the upper gradient errors were 9.43%, 8.40% and 9.49% at times 48, 56 and 64. Potential errors were .91%, 1.30% and 1.26%. An individual gradient discrepancy reached 13.8%, so the 10% statement applies only to the RMS.
* The lower gradient errors were 15.84%, 16.75% and 15.41%. Its maximum radius growth was 146% and only 65.8% of squared charged amplitude remained within radius 24. The upper maximum growth was 5.77% and its minimum contained fraction was 99.90% to the displayed precision.
* After seeing the scheduled scores we examined all 81 overlapping eight-frame windows ending at ticks 240 through 320. Both matched upper launches passed the potential and gradient RMS criteria in all of them, with worst gradient error 9.55% or less. The lower launch passed in 18. The windows share observations and are not independent trials.
* For the equal-E₂ upper packet the final RMS radius with coupling differed by less than 6 × 10⁻⁷ in physical length from its zero-coupling control. Its paired gradient agreed with the independent time-dependent prediction within 2.88 × 10⁻⁸ relative L². The same agreement for the lower packet was within 6.79 × 10⁻⁷. No hard excursion guard was triggered.

Secondary upper observations at times 72 and 80 still met the scheduled RMS thresholds. The maximum radius growth by the latter time was 9.06%. The term “sustained” in this experiment refers only to the specified finite observation interval.

## Volume check and replay

Repeating the equal-E₂ upper launch on a side length of 800 instead of 700 changed the primary paired gradient by 1.72 × 10⁻¹⁵ in relative L². This verifies empirical agreement of these boxes without invoking the stricter boundary isolation used for R109's short pulse.

Use `sh replay.sh`. The binary fields follow R109 format.md. Each pilot contains only the tangent trajectory. To reacquire, first run `sh launch.sh lowpilot` and `sh launch.sh highpilot`, then `python3 match.py`. Finally run `sh launch.sh NAME` for lower, equalE, equalL and equalE800. The continuous diagnostic was designed after the original N700 equal-E₂ profiles. The two thresholds and calibration rules in protocol.md predate the runs.
