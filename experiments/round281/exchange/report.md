# The counter phase in one tensor exchange channel

A single momentum step of 2π/5 is one of the transfers removed by R271. Its coefficient is exactly zero after averaging. In contrast, several smaller changes covering the same interval give nonzero coefficients. Multiplying their normalized phases around a rectangle measures a product modulo five. This is a coherent comparison of separate elastic transitions. It does not describe a single packet traveling around a loop or require a physical interpretation of a quantum amplitude.

## Construction

Write δ=2π/5, ζ=exp(iδ) and let r denote the signed effective counter twist in the transverse band. Choose sides aδ and bδ in the plane of microscopic momentum phases. For each vertex set W by bisection so the charged wave remains at its initial frequency. Its squared spatial eigenvalue parameter λ starts at the lowest XY value plus 3.90J. The neutral partner changes by the opposite vector. Choose its two momenta symmetric about the transverse spectator offset given in protocol.md. Since the offset is perpendicular along a coordinate with no transfer, both neutral frequencies agree exactly by reflection. The neutral states use plane waves in the same physical origin convention. Opposing edges use the reversed neutral preparation. The full product cancels arbitrary per-state phases on both legs.

Apply the R268/scatter tensor at each edge with the R271 triangular filter at both ends. A neutral vertex contributes only at its own transfer. The charged vertex at that transfer contains the physical overlap ⟨out|in⟩ of the two cell eigenvectors. The remaining factor is real. Across opposite edges, translation by whole periods preserves the dispersion and the spatial factors, including the W solution. Reverse traversal conjugates the coefficient. Thus the real factors occur in equal pairs. The nontrivial phase can be derived without a fit.

For T acting by (Tu)ⱼ=uⱼ₊₁ and Z acting by (Zu)ⱼ=ζʲuⱼ, one has TZ=ζZT. A δ shift of momentum in X conjugates the cell by A=Z⁻¹, and one in Y by B=Tˢ, where rs=1 modulo five. Thus AB=ζˢ BA. All intermediate overlaps on opposite sides cancel except for the phase comparing two compositions at the corners. With the incoming-times-conjugate-outgoing convention the resulting normalized loop phase is ζ^(sab). R281/topology uses the opposite overlap convention and obtains its conjugate. This follows from the translated eigenvectors and is insensitive to the magnitude of a nonzero exchange.

## Checks

There are 256 combinations of twists, lengths and refinements per subdivision choice. With direct steps the filter products are mathematically zero and numerically below 4 × 10⁻⁶⁶. panel.py also records a diagnostic phase of the bare term. It is not a measurable phase of the zero coefficient. With three or five subdivisions all 512 loops have nonzero coefficients and the largest phase chord error is below 3.4 × 10⁻¹⁵. All energy and momentum mismatches were below 1.8 × 10⁻¹⁴. Rephasing the eigenstates did not affect the result. Replacing complex overlaps by their moduli gives phase zero. That last control is a change to the vertex, not a local commuting realization of the original probe.

The follow-up used seven subdivisions. With an initial X coordinate of .14 subdivision units, four of sixteen paths had no solution in the specified W interval. The fifth-step spatial energy exceeded the allowed target. The twelve feasible paths passed. Reducing the offset to .07 gave sixteen feasible passes. This is a reported sensitivity to the chosen kinematics.

## Scale limit

The arithmetic rectangle spans a finite fraction of the microscopic momentum period. Its charged frequency was about 2.04 at resolution 1 and 140.08 at 64. The whole path does not remain at a fixed physical energy as the spacing goes to zero.

For a rectangle with fixed physical half-widths .3 and .4, near zero momentum the leading phase is curvature times area. Differentiate the isolated cell eigenvector using the other eigenvectors. With H the cell matrix and E its eigenvalue, the coefficient for the selected convention is

    −2 Im Σⱼ≠₀ ⟨0|∂ₓH|j⟩ ⟨j|∂ᵧH|0⟩ / (Eⱼ−E₀)².

Multiply by .48h². At refinement 128, the measured phases for twists 1 and 2 were 6.28505 × 10⁻⁷ and −1.06097 × 10⁻⁸ rad. Both agree with the derivative prediction within five parts per million of the leading term. Opposite twists give opposite phases. This is a finite-scale discriminator. It supplies no nonvanishing continuum gravitational effect in these settings.

Run sh replay.sh with R250/stress and R268/scatter in the same research tree. See R283/backreaction for a direct variational model using these vertices.
