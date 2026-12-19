# One counter reading cannot determine a clock shift

**There are freely evolving, spatially uniform backgrounds that give exactly the same counter reading as vacuum and a different local frequency statistic.** At the same detector reading, the two lowest charged phases can also shift in either direction. This result concerns the endpoint of the extended pulse in R220 and its linear response to the background. It allows measurements at more than one time to carry additional information.

## Exact obstruction

Let a be the uniform initial neutral displacement and b its change from the previous slice. The neutral field evolves without a drive according to

    nₜ₊₁ = (2+h²fₜ)nₜ − nₜ₋₁ − h² nₜ⁵/d⁴,   n₀=a,   n₋₁=a−b.
    pₜ = γ nₜ/√(1+nₜ²).

The probe is infinitesimal. Over the 20d ticks, the R220 measurement D is the final counter difference at the launch site. It is calibrated with a pulse that starts on both slices with its two cosines in phase and is repeated every fifth X and Y site. A spatially uniform field reduces its dynamics to a 5×5 periodic square with five counter values at each site. A Y step shifts the counter by x, the fifth link is the identity and the fourth is the inverse of the first. Thus the instantaneous transverse Laplacian coefficient is K(1−2pₜ). Let P be the eₜ²-weighted time-average of pₜ. The local transverse RMS frequency shift is defined as √(1−2P)−1.

Both D and P are analytic in a,b near vacuum. Using exact decimal input parameters as rational numbers, exact.py differentiates the 125 real components at zero, before converting the results for display. The factor √5 multiplying D clears the detector normalization. All determinants of the map from (a,b) to (√5D,P) are exactly negative. In physical detector units, the determinants for d=1,2,3 are −.000109073, −.000223515, −.000336748. The derivatives of D with respect to a are −.00294049, −.00275306 and −.00269121.

Because the latter derivatives are nonzero, a smooth function a(b) exists locally with D(a(b),b)=D(0,0). On this curve

    a′(0) = −D_b / D_a,
    P′(0) = P_b − P_a D_b / D_a = det ∂(D,P)/∂(a,b) / D_a.

The derivatives of P are +.0370934, +.0811879 and +.125129. Hence a single D is insufficient even for unforced uniform backgrounds with infinitesimal changes in preparation. The same conclusion follows for RMS because its derivative with respect to P is −1 at zero. An independent time calibration is needed to assign a frequency.

## Explicit phase clocks

We solved the level equation at b=±.0002/d and ±.00005/d, including the full neutral fifth-power term. An independent Y Fourier calculation propagated the counter signal at 48 and 64 decimal digits. The largest absolute errors in the vacuum reading were respectively 7.28×10⁻⁴⁰ and 4.82×10⁻⁶². The fitted initial displacements agreed within 2.48×10⁻³⁷. Omitting the neutral fifth-power term moved D by at most 2.15×10⁻¹⁷ in these examples.

For d=3 and b=+.0002/3, a≈−.00169944704 gives the vacuum reading .01330042363745. The RMS shift is −8.34136×10⁻⁶. Separately propagated lowest charged modes have fractional phase shifts −8.34200×10⁻⁶ and −8.34242×10⁻⁶. With b=−.0002/3 and its own matched a, the phase shifts are +8.34317×10⁻⁶ and +8.34320×10⁻⁶. The two clock phases are computed in double precision by projecting a vacuum positive-frequency launch back onto its vacuum component and dividing the accumulated phase change by the vacuum phase. All 36 RMS and phase comparisons agreed with their first derivatives along the level curve within .00856%. The exact proof applies to D and P. The phase comparisons are numerical.

This construction identifies a preparation dependence within a specified microscopic law. No external timing manipulation is applied during propagation. It requires an extended pulse, a known interval, and an infinitesimal approximation. It makes no assertion about arbitrary probes or the origin of time.

Run `sh replay.sh` here using standard Python 3 libraries.
