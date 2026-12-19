# R1202 | Does a moving clock keep time with completed edges?

**The completed lattice reproduces the homogeneous clock, including its preparation error.** At the finest mesh the extra edges change the moving point phase by at most 7.55×10⁻¹⁰ radians. The rigid Gaussian nevertheless gives a −1900 ppm timing error on one interval. Almost all of this discrepancy already occurs in a linear continuum calculation. The independent [R1203 tilted preparation](../../round1203/tilt/report.md) tests the boost of the evolving solution.

## Direct clock test

This [periodic one-dimensional experiment](protocol.md) uses the five-label invariant sector, the [R1201 equations](../../round1201/slow/report.md), B=.95, Ωh=.8, W=12 and A=.009208151015845567. The two initial fields are at rest and rigidly moving at v=√(B/5). Each starts with its own edges at equilibrium, z=−D(g²)/2 and p=0. We coordinated the [scope](scope.md) before running. The rigid Gaussian uses contraction, a phase gradient, the transformed carrier frequency and advection of the envelope. It implicitly assumes the internal profile remains rigid on the initial tilted slice.

Measure positive first-harmonic phase θ at x=vt and at x=0 for the rest clock. Invert the measured rest calibration to obtain indicated age a(t). Rate error on a pair is 10⁶[(a₂−a₁)/(τ₂−τ₁)−1] with τ=t/√1.25. We sampled every .25 from 0 to 60 and used all 11,476 pairs separated by at least 20 proper units. Whole-span and worst errors therefore concern distinct tests.

|h|Max phase difference to rest at τ, rad|Whole ppm|Worst ppm|Max moving phase difference to homogeneous, rad|Max interval effect of edges, ppm|
|---|---:|---:|---:|---:|---:|
|1/2|.013160|+45.49|−2091.90|3.12×10⁻⁷|.01916|
|1/4|.010743|+196.31|−1947.59|5.32×10⁻⁸|.00308|
|1/8|.011168|+233.90|−1911.69|1.23×10⁻⁸|.000708|
|1/16|.011274|+243.28|−1902.73|3.03×10⁻⁹|.000172|
|1/32|.011301|+245.63|−1900.49|7.55×10⁻¹⁰|.0000429|

The finest whole-span error corresponds to an indicated age excess of .013182. The worst pair is 27.25–55.25 on every mesh. Extrapolating the last two meshes in h² gives +246.41 ppm whole and −1899.74 ppm worst at this cadence. A 500 ppm whole-span criterion would miss that excursion. The last observed orders for moving phase and final L² displacement, velocity and forward gradient differences to the homogeneous solution are 2.006, 2.007, 2.007 and 2.007. These comparisons subtract trajectories at the same h.

The finest moving trace spans 3.600 cycles and retains at least .8729 of its initial amplitude. The stationary clock spans 4.021 cycles and retains ≥.858. Moving phase steps lie between .09295 and .09627 rad. The minimum fraction of energy within 24 of the nominal path is .9820 moving and .9582 at rest. Neither signal loss nor an ambiguous phase lift explains the clock discrepancy. The short run does not establish persistence over many cycles. Clock records (`clocks.csv`) · Field diagnostics (`fields.csv`) · Paired shifts (`shifts.csv`)

## Source of the residual

At h=1/16 the worst rates for amplitude factors 1/64, 1/4, 1 and 4 are −1909.28, −1908.94, −1902.73 and −2111.81 ppm. In the additional [weak test](linear.md), extrapolating the 1/64 runs from h=1/8 and 1/16 gives −1906.296 ppm. The independent exact free Gaussian integral gives **−1906.298 ppm** on the same sampled pair. Substantial error can arise before nonlinear effects or edge exchange.

At finite width the prescribed rotated and advected rigid data include both signs of the free temporal frequency. Removing the backward part from both free signals gives a worst −320.50 ppm at W=12. This filtering changes both initial conditions and serves only as a diagnostic. At fixed time, the leading large-width phase difference is

    θmoving(t) − θrest(t/γ)
        = B [sin(2mt/γ) − γ⁻² sin(2γmt)] / (4m²W²) + O(W⁻⁴).

Only the backward components contribute at this order. The expression is asymptotic, and at W=12 even the sign of its worst rate is wrong. The full Gaussian integral is needed in this regime. [Derivation and limits](methods.md) · Free solutions (`free.csv`) · Large-width check (`wide.csv`)

## Edge preparation

The microscopic edge coordinate y=z+F responds to time-varying strain. The following are maximum L² norms at integer times 0 through 60 for the moving clock. Here F=D(g²)/2 and Ω=.8/h.

|h|Equilibrium y₀=p₀=0|Residual after subtracting F′(0)sin(Ωt)/Ω|Equilibrium with p₀=−F′(0)/Ω|Bare z₀=p₀=0|
|---|---:|---:|---:|---:|
|1/8|6.67×10⁻⁷|1.79×10⁻⁷|1.79×10⁻⁷|4.07×10⁻⁶|
|1/16|3.09×10⁻⁷|4.36×10⁻⁸|4.36×10⁻⁸|3.97×10⁻⁶|
|1/32|1.52×10⁻⁷|1.08×10⁻⁸|1.07×10⁻⁸|3.95×10⁻⁶|

The first response scales approximately as h. Preparing the momentum removes it to the accuracy measured. The bare launch has a small but nonvanishing edge mismatch. Its velocity discrepancy at 1/32 is 7.45×10⁻¹¹ versus 2.72×10⁻¹¹ with prepared edges. The bare case here leaves the clock almost unchanged on this interval. It cannot exclude the instability of other unprepared data given in R1201. Edge norms (`leading.csv`)

## Verification

The [fourth-order symplectic solver](clock.cpp) conserved relative total energy to 8.65×10⁻⁹ or better across 84 recorded runs. Halving dt at h=1/16 changes the worst timing estimate by .000008 ppm. A separate DOP853 implementation (`edgecheck.log`) in y,p agrees within 3.1×10⁻¹¹ rad on the edge-induced phase shift at h=1/2. With the denser cadence (`dense.csv`) of .125 at h=1/16 the peak is −1902.824482 ppm versus −1902.824474 from independent R1203 runs (`../../round1203/tilt/rates.csv`). At .0625 the peak is −1903.22, illustrating the importance of pair sampling for sub-ppm comparisons. Run bash replay.sh for the archive audit and independent Fourier controls. [Methods](methods.md) · Validation log (`replay.log`)
