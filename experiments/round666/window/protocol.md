# R666 • Weak branch instability window

At .407 the R641 even j=2 pole has Ω=.021306 and binds just below mass m₂=.81765014, with signed frequency 2ω−Ω. If the neutral 1/r potential controls its level spacing, the mass defect m₂−2ω+Ω should scale with δ=m₁−ω where m₁=.41562694. Start the continuation at fixed ratio (m₂−2ω+Ω)/δ≈2.9. The j=−1 radiation channel opens when ω+Ω>m₁, which this estimate predicts across the interval .407… .414. Locate the complex outgoing roots near that target and inspect their power decomposition, action and growth. A positive rate establishes linear instability of the approximate radial core. An unsuccessful root search cannot establish stability.

Compute R486 mixed profiles at .407,.408,.409,.410,.411,.412,.413,.414 by Newton iteration of the native harmonic equations at fixed ω with N4. Use h=1, R500 and continuum time, fourth-order spatial stencil. Retain the outgoing condition. Check h=.5, R and harmonic convergence on selected profiles. Near the opening of the carrier's own 2ω radiation at .40882507 there is substantial uncertainty from the Coulomb tail. Reject stationary solves violating the stated residual or collapsing to vacuum. Examine the carrier flux separately from pole growth. 

At .410 the fixed 2.9 guess jumps from the descending branch to a different nearly degenerate line. Use the smooth ratio extrapolation 2.9−.013(i−407), where i=1000ω. Identify the same pole by normalized near-center overlap and account separately for other poles. Test j=2 bound modes below m₂′=.67249851 with Ω≈.15994 at .407. These have direct access to j=0 outgoing radiation and may be faster at larger ω. Initial defect ratio 1.56. 

Correction before scoring the secondary scan. At .407 the secondary defect .67249851−.814+.15994=.0184385 is 2.137δ. Keep the earlier 1.56 scan exploratory and use 2.137 for the intended check.

Derive the limiting binding ratios without fitted parameters. Weak universal potential U solves the Schrödinger–Poisson system in r√(2m₁δ). A spectator mass m₂ should see an attractive potential −(m₂/m₁)²U, giving its ground-state defect ratio λ = −E₀ m₁/m₂. Check both internal mass bands and derive whether the signed opposite open channel persists at arbitrarily weak binding. A nonzero overlap integral is still required for growth.

Weak endpoint extension at .415 and .4154. Solve h=1 R1000,1200. The old 10⁻³ vacuum cutoff excludes the latter expected amplitude .00094, so use a 10⁻⁴ cutoff for these trials and require the central amplitude to scale with binding. Since γ may be below numerical roundoff, use signed flux divided by −2S as the independent estimate and check its stability near the expected branch. Repeat .414 controls, complete .411 secondary branch with nearby seed. 

The alternate root at .414 with ratio 2.802323 is faster than the continued mode and carries appreciable j=0 outgoing power. Follow this root under h, R and harmonic refinement. Inspect its limiting behavior at .415 and .4154.

Probe inversion-odd j=2 partner near the second defect ratio. At .407 R655 measures γ≈.109×10⁻⁶. Check whether its negative-frequency j=−1 leakage is suppressed faster than the even partner closer to zero binding. 

At .415 and .4154 the massless j=0 channel dominates the continued mode. Repeat with h=1 R1500 and with N5 on the initial domain. The signed-flux estimate is the primary endpoint result because Re z approaches double-precision resolution. Also sample .413 neighboring branch to bracket the crossover.
