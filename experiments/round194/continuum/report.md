# A continuum calculation predicts delays of either sign

The R188 slab has a well-defined candidate continuum scattering response even as the direct change of the neutral propagation speed vanishes. An independently discretized continuum calculation reproduces both surviving contributions and explains why the sign depends on the pulse width. It does not supply a nonzero direct modification of the wave cone.

## Removing the microscopic time oscillation

Factor the four-tick profile eₙ out of the field. After multiplying the equation by eₙ, the temporal difference becomes the divergence of a flux with weight eₙeₙ₊₁. A nearly constant flux across each microscopic period adds the inverse weights, giving the effective temporal stiffness H_t=1/⟨1/(eₙeₙ₊₁)⟩. Define αⱼ=⟨eₙʲ⟩/H_t. This yields α₂=1.00000927, α₃=1.00177634, α₅=1.00532916 and axial speed 1.09950905. The charged frequency at zero axial momentum is .4646722055. These agree with the low-branch limit in R186. This is a low-frequency asymptotic calculation, without a global convergence proof for arbitrary initial data.

## Which degrees of freedom survive?

The transverse charged eigenvector multiplies a complex axial field X obeying a massive Klein–Gordon equation. The unperturbed pulse U obeys the massless equation at the same speed. The neutral background driven by |X|² separates into three transverse masses. The induced charged perturbation Y is driven by UX. Its contribution Z to the recorded neutral correction is driven by Re[conj(X)Y]. A distinct term J is driven by the product of U, |X|² and the neutral background weighted by the charge density. protocol.md gives the exact coefficients of all seven continuum equations.

In the transverse mean the direct interaction of U with a prescribed scalar background has zero leading coefficient. The transverse link divergence sums to zero, U has no transverse difference and each smooth axial second difference in the interaction carries an additional ε². The remaining correction is γ²(Z+κJ). It is even in γ. The R188 response has κ=1. The alternative tanh response has κ=2/3. Both have the same first derivative at zero field.

## Comparison to the discrete model

All shifts use the R188 amplitude-orthogonal projection around the vacuum peak and are in units of 10⁻⁶. The continuum calculation weights partial time intervals at the edges of the ±5 window.

* For width 3, Z contributes +.822554 and J contributes −1.004722. Their sum gives −.182168. For tanh the total is +.152739. Neglecting the higher transverse masses in the neutral background misses .0776% of J.
* The ε=1/32 lattice values after removing the direct term agree with these two totals within .167%. The feedback and saturation terms agree individually within .026%. The direct term at that spacing is still +.037008. Including it makes the lattice total 20.16% smaller in magnitude for the original law and 24.06% larger for tanh. The latter comparison reweights the perturbative coefficient. It is not a separate nonlinear tanh run.
* With width 2 the shifts are −.214002 and −.035514. With width 4 the shifts are +.018079 and +.527963. Both signs therefore depend on the incident profile. At width 3 the residual after fitting amplitude and shift is 7.35% of the change for the original response and 81.64% for tanh.

## Numerical checks

The original refinement from 20 to 40 points per unit missed the .5% target in two near-cancellation tests. The largest discrepancy was 3.97% for width 4 with κ=1. We retained that result and repeated all widths at 80 and 160 points per unit. The largest last-step relative change was .241%. The free pulse differs from analytic bidirectional wave propagation by at most 3.85×10⁻⁵ in normalized amplitude across all widths at the finest spacing. This is larger than the field perturbation. We evolve the perturbative coefficients directly and never extract them by subtracting an analytic vacuum trace from a numerical active trace.

Run `sh replay.sh` with Python 3 to check the raw records and repeat both numerical comparisons. The R188 reference is bundled as slab.json. To reacquire the independent continuum trajectories in a separate copy, run `sh run.sh` and `sh extra.sh` with Clang and C++17.
