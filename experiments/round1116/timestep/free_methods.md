# A free-wave estimate for the detector's discretization error

The data of an interacting core are not the data of a free field at late times. The free comparison below estimates how much dispersion would change the phase of an initial Gaussian under the same stencil. It uses no adjustable frequency or source.

## Vacuum field

The free y=1 harmonic has mass m=√[(2−2cos(2π/5))/8]. Its complex displacement q initially equals one half the real launch amplitude times the axial and transverse Gaussian envelope times exp(ikz), with k=γmv. In this note p is the Fourier variable in the z direction. For axial envelope width W_z the z spectrum is Gaussian with normalized coordinate W_z(p−k). The initial velocity of each displacement mode is −i[γm+v(p−k)]q. This includes the envelope derivative. Use W_z=70/γ for the axial comparison. For validation use 70, matching R1103's recorded free case.

In continuum space the transverse integral at cylindrical radius ρ has measure exp(−u) J₀(ρ√(2u)/70) du for u≥0, and transverse frequency squared λ=2u/70². [free.py](free.py) integrates over u from 0 to 40 and W_z(p−k) from −8 to 8 by Gauss–Legendre quadrature. At finite spacing h, [radial.py](radial.py) instead diagonalizes the exact fourth-order cylindrical radial stencil with its axis and reflected first ring. The transverse weights are products of the Gaussian's eigenbasis coefficients and eigenvector values at the measured ring. The outer finite grid used for the spectral estimate is smaller than the nonlinear simulation domain. High-momentum components of a width-70 Gaussian are very small. Larger-radius checks (`radialcheck.log`) test the quadrature and truncation independently.

Axial dispersion is exactly

    D(p) = 4 x (1+x/3)/h², x = sin²(ph/2),
    Ω² = m² + D(p) + λ,   Ω_d = 2 asin(dt Ω/2)/dt.

For continuous space D=p². For continuous time Ω_d=Ω. Define B=[γm+v(p−k)]dt/sin(dt Ω_d), taking the continuous-time limit when appropriate. The propagated mode at z=vt is

    (1+B)/2 exp[i(vp−Ω_d)t] + (1−B)/2 exp[i(vp+Ω_d)t].

Both frequency signs matter for a prescribed displacement and velocity. At finite h each axial mode is further multiplied by the eight-node interpolation response at fractional position vt/h, matching the simulation detector. Integer t from 0 to 8,000 and transverse radii 0, 10, 20 are used. At radius ten this solver reproduces the uncontracted R1103 archived complex q to relative RMS 3.07 × 10⁻¹² at rest and 2.94 × 10⁻¹² at speed .2. Moving from the production radial h=1 spectral grid to a 35% larger one with 510 axial nodes changes the fitted slope by less than 10⁻⁸ ppm. The smaller h=.5 grid has a change below 10⁻⁶ ppm. These comparisons concern free propagation only.

## Scale and sign

For a single carrier in the continuum at the nominal detector, the slope is γm−vk=m/γ. Leapfrog adds Ω³dt²/24 at leading order, giving a fractional residual relative to a rest comparison of m²dt²(γ⁴−1)/24. The centered spatial stencil has D=p²−p⁶h⁴/90+…, and the leading pure axial plane-wave correction is −k⁶h⁴/(180m²). The finite Gaussian computation includes the full envelope and detector.

| v | Radius | Continuum lab residual, ppm | Time bias dt=.1 at h→0 | Space bias h=1 at dt→0 | Combined h=1 dt=.1 | Combined h=1 dt=.05 |
|---|---:|---:|---:|---:|---:|---:|
| .2 | 0 | 9.681 | 6.11635 | −.01143 | 6.10494 | 1.51764 |
| .2 | 10 | 9.694 | 6.11638 | −.01143 | 6.10497 | 1.51764 |
| .2 | 20 | 9.733 | 6.11646 | −.01143 | 6.10505 | 1.51766 |
| .3 | 0 | 22.726 | 14.92492 | −.15684 | 14.76833 | 3.57443 |
| .3 | 10 | 22.754 | 14.92499 | −.15684 | 14.76840 | 3.57445 |
| .3 | 20 | 22.839 | 14.92521 | −.15684 | 14.76861 | 3.57450 |

At ρ=10 the spatial-only effect drops to −.000714 and −.009812 ppm when h is halved, consistent with fourth order. The nonzero free continuum residual includes real preparation and dispersion effects. It is excluded from the discretization correction.

## Transfer assumption

For each rest and moving path, add to the observed coarse interacting phase the difference of free phases at target and coarse discretizations. Then repeat the entire inverse calibration and endpoint analysis. This operation transfers the discretization-induced shift only. It is approximate because the nonlinear core changes shape, spectral weights and carrier frequency. The [forecast](prediction.md) is independently testable on the smaller time step. The spatial estimate has no direct nonlinear isolated h-refinement in this run.
