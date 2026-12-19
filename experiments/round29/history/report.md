# Can a clock field distinguish two histories with identical causal data?

A massive field with stable parameters distinguished the two histories. Counting the cycles of a nonlinear field gave a biased ratio of elapsed times. Using its amplitude and phase together recovered the ratio to within 0.0003 in clean data. Allow the field's mass scale to drift freely and the ambiguity returns exactly.

## Two prescribed histories

Use one spatial dimension and metric $ds^2=a(t)^2(dt^2-dx^2)$. Compare a flat history with $a=1$ to a curved one with $a=1+t^2/3$. Both give the same causal order. The volume element is $a^2 dt\,dx$, so sampling at rate $ρ/a^2$ per physical volume gives identical event statistics, including counts. This is the round 28 counterexample. The only additional data here are field readings at a fixed location.

The marked intervals are [−0.5, 0.5] and [1.25, 2.75]. Their proper durations are integrals of a over t. The ratio of the second duration to the first is 1.5 in flat space and 3.496622 in the curved history. The simulation prescribes both metrics. It does not derive a metric from field dynamics.

## What the fields measure

For a minimally coupled scalar in two spacetime dimensions, the metric factor in the kinetic term cancels because the inverse metric contributes $a^{-2}$ and the volume element contributes $a^2$. A potential term retains the factor $a^2$. A massless plane wave $e^{ik(t-x)}$ therefore has identical phase in both histories. We use this wave as a model light signal. At the detector its unwrapped phase $s=4t$ supplies sampling marks. We match the same coordinate wave across histories. A source locked to an independent proper clock would introduce another physical standard.

For a spatially homogeneous complex field use

$$
u''(t)+a(t)^2 m^2 F(u)u=0,\qquad
F(u)=1-β\log |u|^2 .
$$

Set β to zero for a linear massive probe and to $0.1/1.3$ for the nonlinear probe. With $m=\sqrt{1.3}$ the latter reproduces the flat neutral logarithmic equation from round 21. Extending that reduced equation to this background is an additional modeling assumption. Initialize once at −0.5 with $u=1$ and $u'=ima$ for equal initial proper rotation rate. Continue through the gap between intervals. The two higher m settings rescale the whole potential.

| Probe | Curved phase ratio at m = √1.3 | At m = 4 | At m = 16 |
|---|---:|---:|---:|
| Linear massive | 3.47286 | 3.49964 | 3.49823 |
| Logarithmic | 3.58419 | 3.62425 | 3.61970 |

The light phase ratio is 1.5 in both histories. In flat space both massive probes also give 1.5. For the nonlinear field amplitude changes affect the restoring force, so faster oscillation alone need not eliminate timing bias. An ideal clock postulated to obey $dθ=m\,dτ$ gives the exact ratio by assumption.

## A local correction using a second field

Measure the complex nonlinear field against light phase s. The field equation gives

$$
\sqrt{-\mathrm{Re}(u_{ss}/u)/F(u)}=a(t)m/4 .
$$

Integrating this quantity over each light-phase interval gives m times its proper duration. The unknown constant m cancels in the ratio. This inference needs a known force law, calibrated field amplitudes, spatial homogeneity and a stable mass scale.

Estimate the second derivative by centered differences with second-order one-sided endpoint formulas, then integrate by the trapezoidal rule. At light phase spacing 1/16 rad the clean curved estimate was 3.496328. With independent Gaussian noise of standard deviation 0.0001 per real and imaginary component, all 200 trials gave a nonpositive inferred squared frequency somewhere and were rejected. Differencing amplifies noise inversely with squared spacing. Using every fourth sample retained all 200 trials and gave mean 3.49509 with root mean square error 0.00920. These tests use exact reference phase.

Distinguishing the two candidate histories requires less precision. On the original logarithmic probe add independent phase noise of standard deviation 0.1 rad, sum principal phase increments within each interval and compare the second increment to the first multiplied by the midpoint of the two true ratios. Of 1,000 repeats per history at the finest spacing, 998 flat and 1,000 curved records were classified correctly. This binary classifier assumes the two candidate ratios are known.

## What defeats every field-based test here

Replace m in the curved history by $m/a(t)$, including in the initial derivative. The entire differential equation and initial data now coincide with the flat ones. All three fields agree at every coordinate event. The classifier labeled all 1,000 compensated curved trials flat at the finest spacing. The derivative correction also returns the flat answer. These observations identify the product of rate and conformal factor. A common drift shared by all massive probes remains invisible.

For an ideal clock with rate within a fractional bound δ of one unknown constant, each true ratio R can appear anywhere from $R(1-δ)/(1+δ)$ to $R(1+δ)/(1-δ)$. The two ranges are disjoint when δ is below 0.20848. This bound applies to an ideal clock without readout noise. It is separate from the nonlinear field's dynamical bias.

Run python3 run.py to reproduce results.json. A clean repeat matched byte for byte. Fourth-order Runge–Kutta steps of 1/1024 and 1/512 differed by at most 0.000014 in complex field value at sampled times. Flat and compensated traces agreed within $10^{-10}$. These are numerical checks of prescribed dynamics. They leave open how a microscopic theory would enforce rate stability.
