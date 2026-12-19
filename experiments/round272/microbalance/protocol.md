# R272. A microscopic transverse momentum budget

Follow the R262 weak-wave calculation in the nonlinear five-counter projected model of R250. The R260 detector measurements are still pending. Use the identical charged source and signed beam (X=16, k=1, σ=6), d1 side 120 and d2 side 110. Two simultaneous full sign realizations are required for the budget. The d2 side was decreased to fit memory. Include vacuum source-off signed pairs at matching sizes. Check the 32-bit addressing and guard the device allocation. Preserve the 03:24 UTC GPU deadline.

## Exact signed-wave identity

Take time step and spacing h=.2/d. Let U be the difference between the two neutral fields divided by .0004, retaining the four-step gain. It obeys

    Uₙ₊₁−2Uₙ+Uₙ₋₁=.04[fₙ Uₙ − L Uₙ + Fₙ],

where Fₙ is the signed difference of all nonlinear accelerations divided by .0004. This is a measured forced equation. Neither small amplitude nor fixed charge is required. With D the centered X derivative and ⟨·,·⟩ the full transverse sum, define mⱼ to equal 1 inside −8<W<20 and .5 at the endpoints, zero outside. Let C₀=K+25H, E₂=mean(eₙ²), c²=.04 C₀. Compute raw integrals over both the entire flight through the ±10 upper gate and the ±10 gate itself. The centered moment on a time face is

    Pₙ₊½=−Σⱼ mⱼ⟨D Uₙ,Uₙ₊₁−Uₙ⟩/(c² E₂).

Every transverse translation term drops under the skew sum with D. For s=1,5 put w₁=K,w₅=H. The outward upper flux is

    Σₛⱼ wₛ (mⱼ−mⱼ₊ₛ) ⟨D Uⱼ,Uⱼ₊ₛ−Uⱼ⟩/(h C₀ E₂),

with terms restricted to the upper cut. The inward lower flux is obtained by reversing the cut sign on its links. Keep the two link ranges separate. The input from interactions is −Σⱼ mⱼ ⟨D U,F⟩/(h C₀ E₂). Compute it directly including the outer filter T. Record the pure neutral interaction, neutral stabilizer and all interactions, and recover the remaining charged-density input by subtraction. For the full signed solution the change in P plus h times the sum of outgoing minus incoming flux must equal h times the sum of interaction input. Require relative closure within 10⁻⁵ of the outgoing flux. The massless scalar alone has an external force in this budget. This identity does not count the momentum of the charged field, the undisturbed source, or a complete gravitational sector.

Normalize by integrated R260 free normal stress at W=20. Compare the exact scalar flux with the local stress angle computed independently in the same trajectories. Predict inward (negative) integrated angle and centroid for +16, relative agreement of the two angular estimators within 25% at d2, and an extended-gate pure neutral contribution over half the angular magnitude. Require the matched source-off residual angle below 1% of the active magnitude. Compare the d1 detector history to R260 at identical side as an implementation check and the d2 history to its side 120 counterpart for volume sensitivity. Check gate dependence by accounting explicitly for momentum inside the slab at gate opening. Do not confuse the normalized transverse flux with a measurement of the full normal stress of the microscopic action.
