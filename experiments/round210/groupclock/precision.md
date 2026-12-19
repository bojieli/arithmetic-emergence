# Resolve the group difference below the first-order integration error

The raw .025-time-step clock integral has a residual first-order harmonic mismatch of about 2.2×10⁻¹¹ per γ², small relative to either common coefficient. At γ=.032 this numerical leakage is about 2.25×10⁻¹⁴ in elapsed time. It exceeds the predicted difference 6.5×10⁻¹⁵ in the generated field. Keep the original comparison, including any failures at .064.

Use a second, independently conditioned numerical formulation for the exact response. Write q=q₀+p q₁+p² w, p=γ². The exact forcing for w is

    [(V(p)−V(0))/p]q₀ + V(p)(q₁+p w).

Evaluate the first divided difference analytically using (1/√(1+x)−1)/p=−(x/p)/(√(1+x)(1+√(1+x))). Compute the phase remaining after the known common first order from the power series log(1+z)−z. This uses the theoretical group identity only for the first-order term. Compare with direct phase differencing using eight clock substeps per radial interval and monitor convergence of the explicit γ⁴ coefficient under radial refinement. Distinguish a small finite-time residual in the specified readout from a persistent clock drift.
