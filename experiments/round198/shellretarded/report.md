# A retarded integral reproduces a negative timing projection

The negative center-line shift in R196 does not require a signal outside the causal cone. At a point receiver the finite-difference wave equation gives −.023172×10⁻⁶. A retarded spherical integral using the same charge and matter perturbation histories gives −.023134×10⁻⁶. Both estimates compare waveforms after the causal front has reached the receiver.

## Independent propagation step

For a scalar source F with zero initial data, the solution in three dimensions is

    u(t,x) = ∫₀ᵗ (t−s) ⟨F(s,x+c(t−s)n)⟩_{unit sphere} ds.

The earlier solver explicitly evolves the two final scalar fields. Here the second estimate sums the feedback and density sources on the past light cone of the observation point. The axisymmetric source allows an angular average over μ=cos θ. We use time trapezoids, midpoint angular samples and bilinear spatial interpolation. This checks scalar propagation independently. Both approaches share the charged solver, its continuum approximation and the arrival estimator. R196 averages over a disk, while both measurements compared here use its center point at b=0 and W=20.

## Support and timing

A compact pulse at t=0 relative to launch occupies −29<W<−11. Its speed is c=1.09950905. The induced matter perturbation begins at zero and has the same principal speed. Both scalar sources therefore vanish where |W+20| exceeds 9+ct. The earliest possible arrival at W=20 is 31/c=28.194402. Intersecting a retarded sphere with the allowed source region cannot produce anything earlier. This reasoning uses the continuum equations.

Numerical stencils and interpolation can produce small precursors. Before the bound, the direct solver's largest absolute combined response fell from 4.35×10⁻⁵ to 9.66×10⁻⁶ to 2.05×10⁻⁶ of its own maximum at spacings .4, .2 and .1. The unmasked 1,024-point sphere calculation at .1 had a precursor of 1.24×10⁻⁶. Excluding every sample outside the allowed source region enforces exact zero before the bound. The substantive check is that this removal changes the projected shifts and traces by less than .0022% of the larger individual component scale. At a detection threshold equal to .001 of the scattered response maximum, both solvers first crossed at 30.4.

## Resolution

The original 128→256 angular comparison missed the 1% target, changing a shift by 1.70% on the component scale. We retained this failure and reran with 256, 512 and 1,024 samples. The repeated 256-point records agreed exactly. The last change was below .106%. At spacing .1 the largest difference between the two propagation methods over feedback, density and their two combinations was below .226% of the larger component scale for both trace and timing.

Run `sh replay.sh` here to check the stored records and both angular tests. Use `sh run.sh` then `sh more.sh` in a separate copy for fresh Clang C++17 acquisition. The packaged radial.cpp is the original R196 source. build.py constructs the solver with the integral check.
