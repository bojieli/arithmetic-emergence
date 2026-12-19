# A retarded phase calculation explains the discrepancy

In R242 a local time average missed some phase shifts by up to 1.62×10⁻⁶. Propagating the induced phase perturbation along W reduces the discrepancy to below 4.97×10⁻¹³ in the selected cases. In a separate held-out set of sixty phase observations the largest discrepancy is 1.61×10⁻¹². The correction uses the vacuum operator and initial fields with no fitted coefficients.

## Why the local average fails

The initial clock is a transverse eigenvector ψ repeated along W. Its axial derivative initially vanishes, but a nonuniform scalar field induces a perturbation that can propagate along W during the measurement interval. Let Hψ=λψ and let qₜ denote its unperturbed time amplitude. The projected perturbation u is zero on both launch slices and then obeys

    uₜ₊₁ = [2+h²(fₜ−λ−L_W)]uₜ − uₜ₋₁ + h²Bₜ qₜ,
    Bₜ(W) = K Σ_{positive transverse bonds} (pᵢ+pⱼ)|ψᵢ−Uᵢⱼψⱼ|².

Here p is the filtered neutral field to first order, and U is the counter transport on a bond. Four transverse steps equal one inverse step on this periodic cell, so the two transverse bond weights combine. Averaging the five translates of the clock pairs every link density with all positions. The resulting B is twice λ times the patch mean of p. It depends on W and on time. We then use the derivative of the R242 terminal positive-frequency phase.

## Isolating the mechanism

For the original d=3 pair with initial drift, −ΔP predicts a fractional shift of −5.32419×10⁻⁶. Keeping the microscopic time dependence but suppressing L_W in the projected perturbation gives −5.32461 and −5.32476 in units of 10⁻⁶. Restoring axial propagation gives −3.77718 and −4.08795, matching the independent phase observations. Across the old examples the largest error without propagation was 1.63×10⁻⁶. Thus the temporal convention alone does little to correct the discrepancy.

The old measurements were known when this model was constructed. We froze predictions for six new random pairs before evolving those clocks. At d=2 in the new zero-increment pair, the local calculation gives +.95228 and +.95234 in units of 10⁻⁶. The retarded predictions and measured phase shifts are +.54816 and +.62419. Across all twelve new harmonic means the largest relative error was 7.86×10⁻⁸. Five-translate averaging and the direct transverse-mean prediction agreed within 10⁻¹² absolute in all cases. These are weak-field, opposite-sign comparisons. Terms even in launch amplitude cancel and the linear approximation has an advantage at these small amplitudes.

The reduction relies on exact transverse periodicity and a known background, and it projects onto a specified initial mode. A receiver that only knows its local pulse history cannot generally reconstruct the necessary fields. R248 tests the additional assumptions needed for a spatially varying three-dimensional source.

Run `sh replay.sh` for comparison against the frozen forecasts and observations. Set `FINITE=1` with NumPy installed to regenerate the predictions and held-out clocks.
