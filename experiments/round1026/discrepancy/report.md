# R1026 · Why the early field in R1024 missed the angular forecast

**The dominant M and P error is the transverse mesh in the plane experiment.** The unequal time steps also matter. Both effects enter the *even* field and survive reversing or halving the wave. The original cross-grid subtraction overstates the observable angular signal, most severely for P.

## What changed

Use exactly the 16 R1024 sample times 159,163,…,219, full center fields, and its fixed least-squares projector removing a free playback shift per time and one new monopole knot every four units. Give the projector the same isolated trajectory and tangents in every comparison. RMS divides the Euclidean norm by √2000, including after projection. Never refit a different projector on a different mesh.

R938 labels its records .04 for the longitudinal spacing. The [worker](../../round938/triple/worker.sh) sets the time step to .02 and transverse spacing to 2. R981 and the R976 predictions used .04 for **time** and .5 for spherical spacing in speed-one units. Physical spacing 2 corresponds to 2.806 speed-one units.

I recomputed the plane experiment in [ax.cpp](ax.cpp), preserving the R938 nonlinear 125-channel equations, transverse stencil, physical speed, time integrator and initialization by linear interpolation of the neutral-stripped radial profiles. The medium is uniform in this experiment. The solver exploits reflection symmetry about z=0 and the 65 graph orbits. It replaces the fine second-order axial stencil by a fourth-order stencil at physical spacing 1. Each side initially has a half-amplitude step. Only the first rising edge can reach the center by 219. The launch includes its time derivative, and the dynamics then evolve freely. The radius and positive z extent are initially about 210 versus causal reach 156.1. The active region shrinks with a margin. Every run subtracts its own isolated state from the mean of opposite signs.

At transverse spacing 2 the discrepancy between this rerun and R938 after projection is .25%, .42%, .50% W/M/P of the original projected difference. The corresponding unprojected discrepancies are .16%, .18%, .32%. This controls numerical shortcuts collectively at the original transverse spacing. The direct change from transverse spacing 2 to 1 uses the same new solver for both.

## Direct check using the same grid for both waves

Launch the regular shell with the same free center waveform as the opposed plane pair. With f the first step, H its primitive and r distance in units of c, its launch field and derivative are H(r)/(2r) and f(r)/(2r), zero at r=0. Use the **same axial solver and isolated state** for both waves at step .02. Compare the nonlinear even difference to degrees 2+4+6 from R976 recomputed at time step .02, spherical spacing .5. The prediction includes no fitted amplitude. Errors divide by the corresponding same-grid nonlinear signal norm. The fraction is the norm left after projection divided by the original same-grid norm.

| Clock | Joint error at dr=2 | Joint error at dr=1 | Gross error at dr=1 | Joint fraction at dr=1 | Joint RMS at dr=1 |
|---|---:|---:|---:|---:|---:|
| W | 1.70% | .039% | .031% | .737 | 6.297e−9 |
| M | 7.00% | .162% | .062% | .334 | 7.213e−9 |
| P | 10.59% | .256% | .098% | .353 | 7.789e−9 |

Same-grid results (`same.log`). The angular residual survives when both runs share the identical isolated trajectory. At equal axial and transverse spacings the forecast matches all three projected fields to better than .3%. The improvement includes cancellation of common errors. It cannot be interpreted as a convergence rate for either individual solution.

## Attribution

Write A for the original R938 plane response, S for R981 at time step .04, P and B for R976 plane (degrees 0,2,4,6) and spherical (degree 0) second-order predictions at step .04. C, I and F are the CPU plane reruns with transverse spacings 2, 1, .5 at step .02, and P₂ is P recomputed at step .02. The original error has the exact telescoping decomposition

    e = (A−S)−(P−B) = (A−C)+(C−I)+(I−F)+(F−P₂)+(P₂−P)+(B−S).

For each term x the signed contribution is ⟨Jx,Je⟩/‖Je‖² where J is the fixed projector. The shares sum to one and may be negative. They depend on this path of comparisons. They do not imply statistical independence.

| Signed contribution to R1024 projected error | W | M | P |
|---|---:|---:|---:|
| Replacing the original plane solver A−C | −.66% | −.44% | −.49% |
| Transverse step 2 to 1, C−I | 43.81% | 68.78% | 61.28% |
| Transverse step 1 to .5, I−F | 2.50% | 4.54% | 4.07% |
| Fine plane minus matched-time prediction F−P₂ | −4.81% | −1.24% | −.66% |
| Plane prediction time step P₂−P | 53.77% | 26.26% | 34.27% |
| Spherical prediction minus measurement B−S | 5.39% | 2.10% | 1.52% |

W (`weak.shares`), M (`mixed.shares`), P (`pure.shares`). The transverse changes together account for **73.3% M and 65.4% P**. The norm ratios ‖J(C−I)‖/‖J(I−F)‖ are 14.24, 15.16, 15.07, near the factor 16 expected from the fourth-order transverse stencil. The time-step change is larger than the transverse contribution in W.

As a separate check, use F and the R981 spherical simulation at step .02. These still have different meshes. The projected prediction errors are .27%, 1.18%, 3.34% W/M/P, and the measured RMS values are 6.30, 7.20, 7.75 ×10⁻⁹. This corroborates the signal using a separate spherical solver.

## Additional checks

Halving longitudinal spacing from 1 to .5 at transverse spacing 1 changes the projected plane field by .56% M and .63% P of the original projected R1024 difference. The shares logs include an exploratory fourth-order extrapolation in both spatial directions. Its comparison to P₂ keeps the radial model mesh fixed and includes common monopole errors, so I use the same-grid subtraction for the angular estimate.

Changing only the time step of the radial plane calculation leaves normalized M/P joint discrepancies .696/.669 versus .918/1.012 initially. Increasing its radial step to 2.8 as well gives .139/.147, but that proxy also coarsens the longitudinal direction. In W it increases the joint mismatch from .083 to .120. Direct axial comparisons avoid this ambiguity.

## Replay and limits

Run `sh round1026/discrepancy/replay.sh` from the project root to score stored center histories. [Rerun the axial solutions](rebuild.sh) with `sh round1026/discrepancy/rebuild.sh`. The radial and nuisance caches come from R976 and R1019 and are regenerated when absent. The runs are deterministic, CPU only. The reported changes are finite resolution comparisons without certified continuum bounds. Nonlinear same-grid subtraction also includes any numerical difference in the freely propagating waveforms and terms beyond second order. The comparison includes sign reversal, known isolation and a batch projection. It does not establish online recoverability of the signal or a universal age estimator.
