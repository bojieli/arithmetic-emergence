# Which frequency can a local observer measure?

**An exact common squared-frequency statistic exists, but it does not set all clock rates.** A local displacement gives access to this statistic from the curvature of the return signal. A timer that waits for the first return to zero already detects the sector. This is a calculation on prescribed backgrounds in the same continuum approximation as R210.

## Preparation and readout

Launch a real cosine in the five counter values at one transverse site, with zero initial velocity, constant in the longitudinal direction. In sector r the transverse evolution is u″=−Hᵣu with H the positive magnetic graph Laplacian on the 5×5 torus. A positive Y step shifts the counter by x and a positive X step changes x by one. The corresponding transport factors are exp(2πirx/5) and 1. A reverse edge undoes the shift. The amplitude projected back onto the launch cosine is

    Rᵣ(t) = ⟨i|cos(√Hᵣ t)|i⟩ = Σₖ (−1)ᵏ μₖ(r) t²ᵏ/(2k)!,
    μₖ(r) = (Hᵣᵏ)ᵢᵢ.

If the link weights are positive and identical between sectors, μ₁ is simply their sum at the site. Thus √μ₁ gives a common local RMS frequency with the spectral weights of this displacement. Averaging μ₁ over sites gives Tr(H)/25. R210 measured lowest-band phase clocks, which weight modes differently.

## What first distinguishes the sectors?

Each diagonal matrix power counts weighted closed walks including stays. For fewer than four steps all moving edges retrace and the counter shift vanishes. At four steps the only new loops enclose a unit square. A step in X before Y adds one more to the counter than after Y. The two orientations of each square contribute 2cos(2πr/5) times the product of its four weights. Hence

    μ₁, μ₂, μ₃ are common,
    μ₄(1)−μ₄(2) = √5 Σ_{squares incident to i} ∏_{edges of square} wₑ.

This is local. Averaging over sites multiplies the sum over all squares by 4/25. It gives a measurement of the commutator that implements multiplication for rectangular paths. Inferring ordinary unbounded multiplication from a finite counter would require further structure. Exact integer path counting verified the identity at all 800 sites on 32 positively weighted tori. A separate Fourier calculation recovered it on the prescribed profiles to absolute error below 10⁻⁴⁹.

## Finite measurements

For a small fractional drop δ let τᵣ be the first time Rᵣ=1−δ. Implicitly differentiating the leading quadratic signal gives

    τ₁/τ₂−1 = μ₄(1)−μ₄(2) (`2δ/μ₁`)³/(40320 μ₁) + O(δ⁴).

In vacuum the excess is 6.939×10⁻¹⁵ at δ=.001, within .094% of the cubic prediction. At the first zero it reaches 2.550×10⁻⁵. Each sector was then calibrated separately by its vacuum time. The uniform background shifts both calibrated rates by −3.07743×10⁻⁶ for every threshold, as H scales exactly. On the nonuniform R210 snapshot at t=40 the largest sector difference across sites in calibrated rate is 3.26×10⁻²² for δ=.001, 3.58×10⁻¹⁶ for δ=.1 and 1.14×10⁻¹² at the first zero. At t=80 the first-zero difference is 3.35×10⁻¹³. Local RMS shifts at t=40 differ by up to 3.91×10⁻⁸ between sites while agreeing exactly between sectors at any single site.

The operator norm is bounded by eight times the largest weight, below 1.7. Every excited positive frequency therefore has a decreasing cosine on (0,2), and direct evaluation brackets all roots there. Taylor orders 30 and 40 in t² agreed in time within 10⁻⁴⁷ at 55-digit precision. These are numerical resolutions conditional on a frozen profile. Neither the frozen approximation nor any simulated instrument has been shown accurate to that precision. A curvature estimate needs elapsed-time calibration, and repeating a pulse requires preparation and reset. The common RMS statistic alone cannot serve as evidence for universal elapsed time.

Run `sh replay.sh` with Python 3 in this directory. The R210 profiles are bundled.
