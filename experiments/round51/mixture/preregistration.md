# Is weak arithmetic hopping compatible with transverse tag transport?

Prospective round 51 decision record, preceding all new data. Previous runs found a localized sign traveling along W on the arithmetic graph and multidirectional sign transport on a connected commuting control. The mixed model changes the Y propagation law. It is not a test of the unchanged model.

## Rule, controls and translation

Use dimensions x,y,w,r with r modulo five. Each Y step carries weight 1−η to residue r and weight η to residue r+j(x). The inverse carries the same respective weights to r and r−j(x). Keep X, W and the original real nonlinear wave update. Use weighted squared edge differences in the energy tracker. At η=0 the graph has five disconnected sheets. Compare three j choices with identical starting fields.

* Arithmetic j(x) = x modulo five.
* Folded j(x) = min(k,5−k) with k = x modulo five. This preserves the magnitude of every first-harmonic Y coefficient and changes its phase. The graph still has noncommuting moves.
* Constant j = 1, which commutes with X.

Test both the ordinary and magnetic preparations from round 50 at all η, without changing the shape as η varies. An uncompensated change of origin translates the field by s columns while preserving its residue labels. In local coordinates this evaluates j(x+s). For the pure twisted endpoint also test the correctly relabeled field with r replaced by r−sy in its launch. At η=1 this relabeling should restore exact translation covariance. At η=0 an unchanged launch is the correct translation.

## Independent operand walk

This probe is a separate linear experiment using the same weighted edges. Select a and b independently from 0 through 4. For each starting x residue s, walk X^a Y^b X^(−a) Y^(−b), starting at r=0. Propagate the full distribution, applying both Y weights at every step. Never condition on choosing a twisted branch. Read only final residue and score against ab modulo five. This is a one-pass stochastic walk, not the nonlinear pulse or an externally selected path composed entirely of twisted legs.

For each origin report success balanced equally across the five target residues (mean within each output class, then mean of the five classes). Chance for an input-independent output is 0.20. Call the response sensitive to the arithmetic rule if the origin-averaged balanced success exceeds 0.21 and exceeds both controls by at least 0.01. Call it reliable only if every origin reaches 0.80. Report all scores even when below these engineering thresholds. These gates test the actual output, with no learned remapping. As a homogeneity diagnostic report the range across origins and the range of magnitudes of (1−η)+η exp(2πij/5).

## Moving-field decision

As in round 50, launch opposite signs and measure the difference of nonuniform field and centered velocity in a radius-five ball around the midpoint of the independently tracked centers. The paired measurement is used for physical contrast only. A single-field decoder reads the filtered first harmonic A and the unwrapped carrier phase C at its own center, using the round 50 definition. Fit two separate calibrations on a stationary +0.01 record from origin 0 for each graph, η and preparation. The fixed-offset and relative-frequency rules use exactly the round 50 windows 20–60 and 1–60. Select fixed offset if stationary relative phase coherence is at least 0.5, otherwise select relative frequency. This threshold is motivated by the previous round. Report both separately. All shifted-origin runs use the same unshifted calibration.

During the last half of the run excluding the final sample, each sign must travel at least 75% of nominal speed along the launch direction, have at least 70% energy weight inside radius five in at least 95% of samples, and pass the selected bit criterion (99% correct, 95% above signed margin 0.25). Median paired internal contrast in the ball must reach 0.25 times the initial total and 0.50 of the instantaneous total. Call the conjunction a mobile bit.

For a distinct clock candidate require in addition for both signs that the fitted moving tag/carrier frequency ratio and corresponding rest ratio each differ from unity by at least 0.05, differ from one another by at most 0.01, and the unwrapped moving tag phase residual against the stationary relative-frequency calibration has RMS ≤0.5 radians after removing a constant offset. At least 95% of moving and resting filtered amplitudes must be ≥0.25, all slopes positive and no phase step ≥2.8 radians. This identifies a distinct coherent frequency. It cannot prove dynamical independence.

## Fixed stages

Screen η in {0,.002,.01,.025,.05,.10,.25,.50,1}, all graphs, both preparations, W and X, speed .35, signs ±.004, periods 100 × 30 × 100 and T=150. Confirm the arithmetic X conditions for every η at speed .45 and ±.002 on 160 × 40 × 80 through T=240 at all five uncompensated origins. Repeat the folded X control at origin zero at every η on this grid. Add the η=1 compensated checks at all four nonzero origins on the arithmetic graph. Every stage has its own same-box stationary reference. Use times 76–149 for screening and 121–239 for confirmation. These deterministic simulations do not provide independent statistical trials.

Weak mixing means 0 < η ≤ 0.25. A robust joint weak result requires the same preparation to pass X mobile-bit tests on both grids and all tested uncompensated confirmation origins, plus the arithmetic sensitivity criterion. Report the stronger distinct-clock and reliable-product tests separately. A failure applies only to these preparations, intervals and readouts.
