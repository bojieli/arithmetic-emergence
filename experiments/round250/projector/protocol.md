# R250. A counter projector as a sector-selective scalar coupling

Let Z=XYX⁻¹Y⁻¹ act by a single counter shift and U=2I−Z−Z⁻¹. On an order-five counter, P=I−U+U²/5=(I+Z+Z²+Z³+Z⁴)/5. P is the neutral projector. Use the same free dynamics on every component. Modify the interaction energy alone. Write n=Pq, c=(I−P)q, L=K L₁+H L₅ with H=1+K₀−K and K=K₀/d². Let S=(I−L/C)n, with C=12(1+K₀). Replace the old interaction by

    −γ/2 Σ_{undirected edges} (b(Sᵢ)+b(Sⱼ)) [w_full (Sᵢ−Sⱼ)² + w_short ⟨(cᵢ−Uᵢⱼ cⱼ)²⟩],

with b(s)=s/√(1+s²). The full weights on signed lengths (1,4,5) are (K,0,H), and the short weights are (.8K,.2K,0). Retain the neutral S⁶/(6d⁴) term. The same energy determines both the source and the response. This is one symmetry-preserving rule implemented with a central projector. Its choice of distinct interactions for distinct representations is additional input. It explicitly avoids the assumption of a smooth common interaction versus speed at the gapless limit.

## Direct simultaneous response test

Use the full five real counter components with periodic x of length five, no spatial Y dependence and periodic W of physical length 120. Keep actual transport on Y edges through z↦z+jx. At d=8,32,64, W contains 600d cells. Superpose both lowest charged harmonics at rest and with forward W windings 17 and 19 respectively, plus a gapless wave of winding 3, all on the same two initial slices in the vacuum positive-frequency convention. Use γ=.001 as in R129. Initialize the neutral background with both signs of a checker soft displacement of physical envelope coefficient B=.002 and .001, and both signs of the entire probe combination with amplitudes B/10. Propagate the nonlinear five-counter recurrence without later driving through four updates. Project the odd pulse onto each initial mode, extract the positive-frequency phase and take a centered slope in B. Compare normalized α=−∂Ω/∂B for all modes. The gapless expectation is the full-law transfer slope with two filters, and the charged expectation is the revised-law slope. Require relative accuracy .1% at all resolutions. Include uniformly full and uniformly revised controls.

## Binding reduction and operational criterion

At each observed carrier momentum, use its actual discrete group speed and curvature from the free dispersion. Insert the measured α into the R129 axisymmetric stationary envelope at fixed quarter action and compare Γν(v)/ν(0) to unity. Require the projected law to achieve 1% binding agreement and at least 90% of the full-law gapless response simultaneously on both massive modes for d=32,64. Use the R129 weak-field and mass-residual checks. The direct experiment measures the response supplying the binding vertex. The stationary calculation is conditional on the envelope model, not a direct evolution of a moving bound structure.

## Range test

Examine a counter order m that need not equal five. As a controlled mathematical extension, require a translation-invariant scalar mixing operator whose eigenvalues on the counter characters are full-law weights, with value 1 on the neutral character and between 0 and δ on every other character. Take δ=(1.01^(1/4)−1)/(Γ²−1) at v/c=.9 from the common dilute limit. This applies if those sectors are required to satisfy the same mass-only clock test, not a claim of an observed binding spectrum at all m. Test discrete Fourier lower bounds on the required support. Check fixed degree P(U), the nonnegative filter |Σ_{j=0}⁴ Zʲ|²/25, and exact neutral averaging at m=5,6,7,11,31,127,509,1021,2039,4093. Report whether any fixed central range can retain the discrimination as m grows under 0≤weights≤1. Distinguish counter shift range from arithmetic gate count and from the physical diameter of a general graph.
