# Supplemental extrapolation and an independent spatial diagnostic

Freeze before R1137 finishes. Use R1135 k1 dt=.025 paired with R1123 dt=.05 at h=1 for the primary conditional estimate. Interpolate unwrapped phases at each lab time. If a leading separable c dt² + d h⁴ approximation holds, the estimated continuum pair is

    (4 q(1,.025) − q(1,.05))/3 + 16 (q(.5,.05) − q(1,.05))/15.

Test replacement with R1114 and R1123 time extrapolation, three dt interpolation through order dt⁴, a leading h² assumption, and direct inverse-age extrapolation. An unmeasured mixed term can alter every estimate. The perturbation

    λ × 16/15 × (q(.5,.05)−q(1,.05)) × (1−h⁴) × (1−dt²/.05²)

vanishes on every measured (h,dt) but changes the extrapolated curve. Try λ from −1 to 1 to expose this ambiguity. No convergence certificate follows.

Compare the cylindrical rest phase to the R1121 quiet radial solution at each h, dt=.05. Both use fourth-order stencils and leapfrog, with different symmetry reductions and domain truncations. Report changes of the primary age statistic and observed order of discrepancy. This checks the radial contribution only. A common temporal bias can disappear in this comparison.
