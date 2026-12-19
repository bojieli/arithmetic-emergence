# A local counter pulse weights the earlier part of the observation

The extended pulse samples time differently from the checker-weighted clock statistic. In a spatially uniform field this can be computed directly. On the spatially varying R220 records, replacing the static estimate by this temporal correction alone actually doubles the RMS relative error. Both estimates still pass the 10% target on all twelve samples.

## Temporal weighting

In vacuum a single transverse sector evolves by

    qₜ₊₁ = (2+h² fₜ−h²H)qₜ − qₜ₋₁.

A small uniform interaction pₜ adds 2h²pₜHqₜ to the next update. Propagate this impulse to the detector, then subtract the second sector's result from the first. The coefficient gₜ for the final difference D can be calculated by a backward transpose recurrence. The normalized weights are kₜ=gₜ/Σg. Independent finite differences of the full cell recurrence confirmed the constant and oscillatory controls.

The kₜ were positive at all three tested resolutions. Their time centroids over four units were 1.668, 1.696 and 1.706, earlier than the checker-weight centroids of 1.900, 1.950 and 1.967. If aₜ denotes the normalized checker weight, the largest possible linear difference of the averages over profiles with |pₜ|≤1 is Σ|kₜ−aₜ|. It ranged from .144 to .153.

A constructed control removes the component of a parallel to k and rescales the result to maximum amplitude .001. At d=3 it changes the checker-weighted mean by 8.66×10⁻⁵ but has zero linear response in D. The propagated endpoint shift is −2.529×10⁻⁹ for either sign to four significant figures. Half the signed difference is 1.84×10⁻¹³. Such freely chosen time profiles can require driving. R224 gives an independent undriven construction.

## Transfer to spatially varying data

Using only the measured local patch history, the temporal kernel predicts the correct sign for every R220 case and a maximum relative discrepancy of .569%. Its RMS relative error is .405%, versus .202% for the static prediction using the checker-weighted mean. Replaying the same prescribed history uniformly in space with the complete temporal recurrence changes the kernel forecast by at most .000823% relative. Finite bias within this local approximation therefore cannot explain the discrepancy. The full pulse samples neighboring field values, and the static estimate can benefit from cancellation.

Run `sh replay.sh` here with Python 3. The R220 measurements are included.
