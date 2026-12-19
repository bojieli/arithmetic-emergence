# R1176 | One graph supports both tests, but the cycle hides the arithmetic

**The unmodified Heisenberg graph contains the exact nearest-neighbor five-cycle of [R1160](../../round1160/cycles/report.md). Its own lightest positive band is invisible inside that cycle.** A separate full-graph impulse still identifies the arithmetic under the earlier regularity and measurement assumptions. This specializes the known closure and partition results of [R551](../../round551/cosets/report.md) and [R552](../../round552/closure/report.md). The new checks concern normalization, full-field replay, leakage and recovery on active backgrounds.

## Exact couplings

Use the 125 real fields on H₅ with right hops X and Y, M=(ΔX+ΔY)/8, ΔU=2I−U−U⁻¹, and force −u M(u²)/2. Pull back a cycle field f by E f(x,y,z)=f(ax+by mod 5). The map preserves products and normalized inner products, and

    M E = E (Δa + Δb)/8.

Here Δa acts by cycle shifts ±a. The same statement holds for 625 fields independent of the additional coordinate w. Taking **x alone** gives Δ1/8 exactly, with first squared mass .17274575. The x+y choice doubles it. Taking x+2y adds Δ2/8 to Δ1/8. Common spatial derivatives, including a shared discrete stencil, preserve the reduction. Arbitrary nonlinear evolutions lift for as long as solutions exist, given lifted positions and velocities. The full energy per internal site is unchanged. The R1160 rotation diagnostic uses the x harmonics, distinct from the central z polarization in [R1091](../../round1091/memory/report.md).

The 35% R1160 mixture would require ( .65 Δ1 + .35 sin²(π/5)/sin²(2π/5) Δ2 )/8. It cannot be an unscaled pointwise quotient of unit-weight hops since every destination count must be integral. Changing the X,Y weights accordingly and using x+2y realizes it on a modified graph. Neither native size permits the 7, 9 or 11 cycles under a unital product-preserving linear lift. Such a lift maps site indicators to disjoint indicators partitioning the full graph. Equal off-diagonal shift weights in both directions force adjacent fibers to have equal size by edge counting. The cycle size must then divide the size of the full graph. This argument does not classify nonlinear embeddings.

## Full graph dynamics

[Protocol](protocol.md) · [125-field solver](radial.cpp) · Trajectories summarized (`radial.log`) · Reference comparison (`check.log`)

Integrate all 125 real fields on R1160's radial stencil with unit spacing, dt=.05, through t=100. Lift the clockwise width-70 Gaussian with A=.009208151015845567. Compute adjacent-step J from Fourier coefficients of the x-fiber means and take its peak fractional departure. Here the mixed launch adds the second harmonic at amplitude A, keeping the **same nearest-neighbor graph**.

| Launch | Peak at A | Peak at A/2 | Ratio |
|---|---:|---:|---:|
| First harmonic | 1.678675×10⁻⁶ | 2.078294×10⁻⁷ | 8.0772 |
| Both harmonics | .00440116 | .00218978 | 2.0099 |

All four peaks match R1160 within 1.2×10⁻⁹ relative. The maximum transverse norm stayed below 2.1×10⁻¹⁵ of the initial displacement norm. This checks the full-graph realization at the two largest amplitudes. The weak-limit exponents come from the exact reduction and prior selection argument.

For an added z wave of relative size ε=.001, .01 or .1 with the same radial envelope and nominal rotation rate, the peak transverse norm is 1.106 ε and the peak displacement of the projected trajectory from the unperturbed one is 2.722 ε², rounded across these tests. Norms use radius-weighted displacements, sampled every .5 time units, divided by the initial pure displacement norm. The quadratic response is expected at fixed times. Along the lifted trajectory the symmetric linearized operator leaves the sector and its orthogonal complement separately invariant. The nonlinearity can feed back at second order. At ε=.1 the projected charge variation reaches 174 ppm. These finite runs do not prove transverse stability.

A diagonal spatial coefficient preserves the whole sector precisely when constant within every x fiber. Multiplying the spatial Laplacian by 1+.1 cos(2πx/5) keeps the transverse norm below 10⁻¹⁵ yet raises the projected charge variation to 293 ppm by breaking cycle translation symmetry. Using z instead gives transverse norm .00101 and 1.79 ppm. Exact closure and approximate charge conservation are different tests.

## What the observer can recover

[R628](../../round628/response/report.md) samples the spatially uniform vacuum response to an internal velocity impulse at one label, across all 125 labels at 81 times from 0 to 160. Known squared frequencies let a linear filter fit the zero-mode ramp and sine amplitudes with unknown gains and offsets. The first positive band of M has rank ten and squared mass .129194. [R627](../../round627/robust/report.md) identifies H₅ from the sorted normalized row B₁=125 P₁(o,·)/10 under real scalar regular symmetry and exact band assumptions, with .002 separation and .001 common error budget.

The replay (`observer.log`) recovered B₁ to 1.0×10⁻⁷ in one simulation with independent channel gains, offsets, permutation and bounded 10⁻⁷ gain-normalized error. The [R600](../../round600/abelian/report.md) isospectral Abelian realization differs by .4812 after sorting. But P₁E=0. The cycle fundamental lies in the **second** positive band. All fiber-averaged impulse traces (means over y,z at each x) agree between the two laws within 10⁻¹⁴. In fact both operators agree on lifted x fields, hence every experiment confined to that sector is blind to the distinction, even nonlinearly.

**An active background spoils the vacuum filter.** In a [separate test](same.md), linearize about a spatially uniform rotating x wave, subtracting its trajectory exactly. At A the original vacuum estimator misses B₁ by .264 in sorted maximum norm. At A/64 and A/256 it misses by .00340 and .000857. This uses infinitesimal probes, with no detector noise. Halving RK4 step .02 changes these errors by less than 2×10⁻⁹. The centered response is still governed by a time-dependent Hessian.

A [follow-up](combine.md) averages responses on opposite signed launches and interpolates those averages in squared amplitude back to zero. With ±A, ±A/2, ±A/4 and ±A/8 the error drops to 8.41×10⁻⁵, with absolute weight sum 1.949. Including ±A/16 gives 2.79×10⁻⁷ at dt=.01 in this model (`combined.log`). This requires synchronized repeated trials and matched channels. It gives no bound on interpolation biases for competing models and no recovery protocol for one unknown localized clock. The certified joint use of the graph remains separate cycle and vacuum preparations.

Run `sh round1176/embed/replay.sh` from the repository root on CPU.
