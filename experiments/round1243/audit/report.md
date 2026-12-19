# R1243 · Independent audit of the radial clocks

**The 768-unit combined retention and readout result survives an independent implementation.** I found no missing radial factor, sign error or boundary artifact explaining the signal. Three qualifications matter. The combined threshold can conceal lower retention in one mode. The first observed loss of the ordinary raw signal moves earlier with finer sampling. The incident scalar wave in R1241 has a globally problematic uncut continuation, but compact initial data give the same interior result.

## Equations and numerical checks

The [original solver](../../round1242/binding/radial.cpp) advances u=r(X−1), p=u_t with u(0)=0 and the last u fixed. Set z=u(2+u/r)=r(X²−1). Each positive graph edge contributes (δz)²/64, since M is the four-neighbor Laplacian divided by 8. Differentiation gives −(1+u/r)Mz/2. The vacuum linearization replaces z by 2u and the outer factor by unity. [Checks](checks.py) recover the two eigenvalues and confirm the real basis Gram matrix is I/2. The two initial mode projections are therefore half the specified amplitudes. Positive imaginary-axis launch velocities correspond to decreasing argument under conjugate projection. R1241 uses the opposite imaginary sign together with increasing phase, which is equivalent.

The physical gradient on edge i to i+1 contributes B rᵢrᵢ₊₁ (δX/h)²/2 before multiplying by h. Its squared difference factor in u is

    [(i uᵢ₊₁ − (i+1)uᵢ)/√(i(i+1))]²
      = (uᵢ₊₁−uᵢ)² + uᵢ²/i − uᵢ₊₁²/(i+1).

The sum from i=1 to n−1 gives all transformed squared differences including the first edge, less uₙ²/n, constant at fixed boundary. This justifies the centered transformed stencil and the physical interior density. Complex-step differentiation on a random configuration agreed to relative 1.5×10⁻¹⁵. Half weight on nodal terms at r=24 and all edges ending there is consistent. The whole-domain total is per 4π with a label average. Including the missing exterior Coulomb energy BC²/(2rₙ) changes the h=.5 nonlinear total minima from .52963 to .52908 for the envelope and .75247 to .75164 for the Gaussian. Arithmetic log (`checks.log`).

The [independent implementation](audit.cpp) integrates X−1 directly with fluxes weighted by i(i+1) and kick-first fourth-order splitting. The archive uses drift-first splitting. Both read synchronized positions and velocities after the full step. At h=.5 and dt=.125 the maximum absolute discrepancies (`compare.csv`) through 768 for both launches and matched free controls were below 7.6×10⁻⁸ for the first-site fields and 4.2×10⁻⁷ for energies. The independent implementation samples every .25. Minimum interior nonneutral energy relative to launch was .552637 envelope and .777694 Gaussian.

The R1240 profile (`../../round1240/ground/profile.txt`) starts with X=1−U+F Re φ+G Re ψ and velocities ω₀F Im φ+ω₁G Im ψ. The other launch uses F=G=A exp(−r²/(2W²)) and the leading mean Φ=−(m₀²+m₁²)A²√π W³ erf(r/W)/(8Br). The Gaussian factor follows from the radial Green function with source (m₀²+m₁²)F²/2. The nominal W,A arguments are overridden in the envelope input. Neither launch is a proved exact stationary state.

## Which energy passes the free comparison?

The nonneutral diagnostic subtracts instantaneous label-mean kinetic and spatial energies while retaining the full quartic potential. That quantity can exchange energy with the mean. It is not a conserved sum of independent modal KG energies. I separately measured each conjugate projection q using ∫r²(|q_t|²+B|q_r|²+m²|q|²)dr. Each entry divides by that mode's own initial whole-domain value. Averages are over 0,256,512. Minima cover 0–768 at .25 cadence and h=.5.

| Launch | Mode | Nonlinear average | Matched free average | Nonlinear minimum | Matched free minimum |
|---|---|---:|---:|---:|---:|
| Envelope | Ordinary | .69698 | .33272 | .54542 | .00566 |
| Envelope | Central | .61795 | .30359 | .47887 | .00543 |
| Gaussian | Ordinary | .82247 | .31344 | .73940 | .00734 |
| Gaussian | Central | .75733 | .29787 | .70463 | .00479 |

The [fixed-ball theorem](../../round1233/ball/report.md) bounds the free continuum averages by .496861 and .465122. The [moving extension](../../round1239/moving/report.md) allows a trajectory chosen after inspecting the data. For stationary radial data R1233 is the more direct control. The nonlinear averages are substantially higher. In nonlinear evolution the modal quadratic norms vary, up to a factor 1.146 relative to launch in this audit, and a discrete evolution has different dispersion from a continuum equation. These comparisons do not certify continuum nonlinear binding. At t=427.75 the envelope central mode falls to .47887 by launch normalization. Its minimum by instantaneous normalization is .49783, close enough to half that a threshold claim would require refinement. Per-mode data (`bounds.csv`).

## Readout cadence and synchronization

I replayed [branch.cpp](../../round1242/binding/branch.cpp) with the same h=.5 and dt=.125, recording every synchronized step. Subsampling reproduces the published .5-cadence failure times. Full table (`cadence.csv`).

| Launch | Ordinary raw first failure at .5 | At .125 | Filtered ordinary minimum at .125 | Current retention minimum at .125 |
|---|---:|---:|---:|---:|
| Envelope | 2708 | 2660.125 | .38801 | .53240 |
| Gaussian | 1694.5 | 1629.75 | .56399 | .77308 |

The apparent Gaussian shift from 1630 on h=1 to 1694.5 on h=.5 is comparable to the missed dips under subsampling. A delay due to spatial refinement alone is unresolved. Both local velocity-filtered signals still pass every sampled step through 3072. The fixed vacuum-frequency filter can suppress counter-rotation but is not an exact projector onto nonlinear normal modes. Continuous monotonicity between samples is unproved.

## R1241 scalar shell

The empty wave rδX=bc[I(t+r/c)−I(t−r/c)]/2 satisfies the regular radial boundary condition by odd continuation. The implemented derivative has the correct sign. In the h=.5 records (`checks.log`), through t=96 the first-site fields match the rest control within 1.1×10⁻¹⁴. The prescribed plateau is the incoming reference. The interacting central mean minus its resting value differs from that prescribed change by up to .00344 on 280–460, so the plateau prediction must not be described as directly measuring the total field experienced by the clock.

At launch the uncut field contrast tends to b/2 and rδX_t tends to bc/2. Its kinetic energy on an infinite domain diverges. The finite solver fixes the endpoint despite its nonzero prescribed initial velocity there. This is a local simulation of an extended incident background. As a control I multiplied the incoming primitive by a quintic cutoff over r=c·520+64 to c·520+144 and differentiated the cutoff as part of the incoming velocity. The new outer radius exceeds c·520+640. This yields a finite-energy shell with the original clock tail. Across all four signs and durations, changes in detector fields stayed below 1.8×10⁻¹⁴, and radius-24 energies below 2.1×10⁻¹⁵ in absolute units. Taper energy changes the global denominator substantially. For d=24, b=+.02 the all-energy minimum moves from .54538 to .43631. The published nonneutral definition avoids counting the remote neutral shell.

At .25 output cadence the largest h=.5 timing error over all four shell cases was 345.48 ppm or less. Replacing each first-site signal and its rest reference by the even extrapolation (4q(h)−q(2h))/3 changed the peak of each error column by less than .42 ppm. The test still passes 500 ppm. Boundary and detector results (`shell.csv`). These controls test a stationary, spherically symmetric receiver with an externally specified incident waveform.

## Suggested controls

A prospective comparison should freeze the initial scalar depression as an imposed mass well and compare it to a freely released depression without feedback, the fully interacting field, and vacuum. Measure the changing mass profile and outgoing neutral flux. This separates temporary confinement by prepared initial data from self-maintained localization. An exploratory stationary-matrix calculation in [well.py](well.py) indicates this distinction matters. Its estimates (`well.csv`) are outside the fixed audit and do not include the released-background control. A separate nonspherical perturbation test is needed for angular stability.

Run `sh replay.sh` in this directory for the [audit protocol](protocol.md) using the repository Python environment, clang++ and archived R1240–1242 inputs. This repeats the independent evolutions, energy checks and cadence test without changing earlier rounds. [Trajectory controller](run.py) · [cadence replay](long.py).
