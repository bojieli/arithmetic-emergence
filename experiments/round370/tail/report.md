# Measuring the part of the binding energy outside the cube

The R368 static data compare a weak-binding prediction with the measured initial energy E and canonical weighted angular quantity J. Write A for the nominal action, m the band gap, tB the inverse binding energy per nominal action and H half the cube side. The dimensionless diagnostic is (mJ−E)tB/A. It should approach +1 in the prepared continuum limit. This interpretation assumes J plays the role of action. It is an initial energy comparison, not a test that J is conserved or that a particle survives.

I independently reprocessed the initial energy measurements using the actual A,m,tB from the profile headers. The [R368 leading correction](../../round368/lattice/tail.md) captures most of the volume bias. A further prediction explains its small residual, including why one correction can worsen it.

## Three contributions

Outside the initial matter support the prescribed scalar is s=−α/r, α=mA/(4π). To leading derivative order the energy density is exp(2C)|∇s|²/2 with C=s+O(s²). Along unit direction n the boundary is at H/u where u=max |nᵢ|. Integrating the leading and cubic terms outside that surface yields

    ΔE₁ = 2π α² ⟨u⟩ / H
    ΔE₂ = −2π α³ ⟨u²⟩ / H².

For a cube the angular averages are 0.831189636 and 0.700885930. We evaluated them by integrating over one unit face and multiplying by six. The cubic correction is negative because s is negative. Even if one starts at fixed H/R, the leading omitted energy relative to binding need not vanish as R grows.

The periodic identification also reverses the normal derivative at each face. Let the displacement near a seam be a constant plus a|x| in the normal direction. For a hop of length j crossing that seam at offset l=1,…,j−1, subtract the actual squared difference from j²a². The deficit is 4a²l(j−l). Summing gives 2a²j(j²−1)/3. With the half in the energy and one periodic seam for each of three axes we obtain the additional missing energy

    ΔE₃ = α² H⁻² ∫∫(1+y²+z²)⁻³ dy dz × Σⱼ wⱼ j(j²−1).

Both integrals range from −1 to 1. The weights are those of the R365 neutral quadratic stencil expressed in squared hops, including signed terms. The integral is 1.254691356 and the weighted sum is 2.390368. Only the quadratic coefficient enters this leading seam estimate. Higher spatial derivatives, the finite mesh, and the variation of the nonlinear multiplier across a seam can affect the remainder. This is an asymptotic calculation with no fitted coefficients. The measured residuals were known before developing the seam term.

## Test across boxes

Subtract (ΔE₁+ΔE₂+ΔE₃)tB/A from the raw diagnostic. At R=40 the measured span across four box sizes was 0.125728 originally, 0.00017949 after the leading correction, 0.00054605 after also correcting the nonlinear exterior, and 0.00000485 after including the seam. The nonlinear exterior alone makes the estimate worse in this example. The two second-order terms oppose one another. Across all seven radii with multiple volumes the full span was below 0.000014. For the largest available box at each R≥32, fitting an intercept plus a term proportional to 1/R² gives 1.27216 before corrections and 1.00677 after. Changing the minimum fitted R from 24 to 40 changes the corrected intercept from 1.01621 to 1.00379. These are sensitivity checks, not error bars.

This correction applies to a prescribed static initial 1/r tail. It cannot repair a late-time trajectory after waves have crossed the boundary. The [separate time-dependent test](../return/report.md) concerns that problem.

Run bash remote.sh for the cloudml CPU analysis. Scores (`scores.txt`) and all estimates (`all.txt`) include the uncorrected and three successive corrected diagnostics. Data are the original double-precision launch readings from R368, not a new set of independent launches.
