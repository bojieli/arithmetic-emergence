# Does the clock’s internal state matter when its speed is held fixed?

The [previous forecast](../../round55/radiation/report.md) tracked a moving field with two internal phase readings. Tilt of the initial phase changed the speed and internal energy together. Here we vary the neutral launch amplitude independently. We also adjust tilt to match measured speeds across amplitudes.

## How the test works

A real logarithmic wave lives on the five-residue graph, with ordinary links weighted by 0.25 and five-step links weighted by $1/H^2$. Both microscopic spacing and time tick are H/5. The two exact slab reductions are extended transversely and localized along X or W. Their [clock construction and early-time prediction](../../round55/radiation/report.md) are unchanged except for launch amplitude.

Let $c^2=1+0.01H^2$, $u=z/c$, where z is the longitudinal coordinate, and $\theta=-Ku$. Inside the common Gaussian envelope $\exp(-0.05u^2)$ prepare a neutral carrier with position $A_0\cos\theta$ and velocity $-\sqrt{1.1}A_0\sin\theta$. The oscillating residue tag uses the same tilt and an absolute amplitude of 0.01. Each rest control has K zero and the same launch amplitude. No motion or relativistic factor is prescribed after initialization.

The [main protocol](plan.md) crossed neutral peaks 0.8, 1 and 1.2 with tilts 0.32, 0.58, 0.76 and 0.90 in both directions on two meshes (H=1/8 and 1/16) and two circle lengths (160 and 640). We measured both the energy and position of the core within 12 units of the circular energy center. The speed v is the early linear slope of the local center. R denotes its mean core energy divided by the stationary reference mean. Both use times 20 to 40.

For a neutral rest Gaussian, the integrated energy relative to a unit peak obeys
$$
F(A)=A^2(1.2-0.2\log A)/1.2.
$$
With $p=\sqrt{1-v^2/c^2}$ the primary prediction solves $F(A)=pR F(A_0)$. This assumes approximate rest energy conversion for an isolated core. Evolve the [limiting internal oscillator](../../round52/clock/report.md) at amplitude A with the original central tag and time argument $pt$. A constant phase offset uses times 20–40 and cannot alter the slope. We froze predictions before generating the test intervals at times 60–240. The primary comparison requires both fitted phase rates within 0.1% of forecast and closer than the clock measured at rest in coordinate time.

We also retain the earlier screening rules for carrier and tag amplitude, phase resolution, separation, core fractions and speed. In particular, the tag’s global circular center must stay within two units of the core. We kept both that indicator and the separate local tag center because small amounts of distant weight can displace a global center.

## Independent control at matched speed

Holding tilt constant still changed measured speed by about 0.013 across the amplitudes. We therefore [planned an additional control](matched/plan.md) after the early main data, before inspecting late trajectories. With H=1/8 and circumference 640 we interpolated between X tilts and used two secant updates using only early motion. The same settings were then transferred to W. All twelve early speeds were within 0.0000008 of their targets 0.42 and 0.56.

In each direction the 0.8 peak clock ran faster than the 1.2 peak clock. The carrier rate rose by 3.74–3.76% and the tag rate by 3.40–3.41%. Residual late speed differences would predict a change of at most 0.0041% from kinematics alone. At target 0.42 on X the observed carrier difference was 3.755%, compared with a forecast of 3.746%. For the tag these values were 3.409% and 3.403%.

All 12 pairs passed the early energy forecast. Keeping the same measured speed but using amplitude one passed two cases. Supplying the correct initial launch amplitude passed six. Using whole energy with local motion also passed all twelve. These matched cases resolve an amplitude effect without establishing that energy inside a particular aperture is uniquely required.

The amplitude dependence is physically expected in this model. In a neutral oscillator the equation for $Q=Af$ becomes
$$
f''=[-1.1+0.2\log A+0.1\log f^2]f.
$$
At larger peak the restoring coefficient near the turning point is weaker. Different preparations therefore have different intrinsic rates. This is compatible with a common slowing factor applied separately to equivalent clocks. It would be incorrect to treat the 3.75% difference by itself as a failure of relativistic slowing.

## Full amplitude sweep

**All 96 moving cases passed** the two-rate test without readout exclusions. This is a parameter sweep with twelve tilt and amplitude combinations, each repeated on eight related geometries. These observations do not represent 96 independent statistical replications.

Mean absolute carrier and tag rate errors were 0.0180% and 0.0183%. The worst were 0.0551% and 0.0673%. Mean phase RMS errors were 0.037 and 0.054 radians. Late speed differed from the early estimate by less than 0.00045. The tag retained at least 92.4% of its weight within five units. Maximum separation of the global tag center from the local energy center was 1.425. Restricting the tag centroid to the core reduced the maximum to 0.582. Neither screening choice excluded any trial.

Using unit amplitude with measured speed passed 16 of 96. Using the correct launch amplitude with measured speed passed 51. Whole energy with local speed passed 78. Of these, all 48 short-box trials passed, along with 30 of 48 in the larger box. For example, at H=1/16 on X with K=0.90 and initial amplitude one, the carrier error in the whole-energy forecast moved from +0.094% to +0.136% when the circumference increased. The test count is sensitive to changes around its 0.1% cutoff.

Neither alternative omitting time slowing passed any pair. A direct linear fit to the short early phase window also passed none. Retrospective use of the entire history for the energy and speed estimate passed all 96. These comparisons support the joint use of intrinsic frequency and kinematics in this family of solutions. Other mechanisms with similar predictions remain possible.

## Limits and checks

The two rates come from one dynamical field. The evidence is restricted to two extended slab symmetries, a particular family of initial shapes and finite times. The clock approximation explicitly uses a Lorentz factor, a known limiting equation and calibrated rest energy. No claim of deriving the relativistic metric or the microscopic origin of time follows.

We moved the per-site diagnostics onto the GPU. A pilot comparing four earlier trajectories reproduced all 404 reference records in their shared columns exactly at stored precision. Recomputing the oscillator forecasts with half the step changed rate predictions by less than two parts in ten million relative. Early samples in both studies matched the independent longer reruns exactly at recorded precision. The [replay instructions](replay.md) include forecasts, the matched-speed calibration and all controls.
