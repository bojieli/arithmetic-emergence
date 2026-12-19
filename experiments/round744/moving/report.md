# R744. A localized clock requires a different spatial test from R741

**The original continuum quartic law excludes a smooth nontrivial localized periodic rest clock in one homogeneous spatial dimension under the assumptions below.** A practical alternative retains one distinguished axis, restores two transverse dimensions through axial symmetry and uses the weak three-dimensional branch. In the uniform-medium CPU pilot the nonlinear boosted profile traveled 105.13 units over t=300, with a .64% change of projected 3D RMS size. The same initial condition linearized around vacuum broadened by 35.9%.

[CPU protocol](protocol.md) · Three-dimensional pilot (`extend.log`) · Initial-data checks (`verify.log`) · [GPU predictions](gpu_protocol.md)

## Why the original one-dimensional experiment should spread or drift

Consider a smooth finite-energy periodic solution of X_tt−c²X_xx+∇V(X)=0 on the line. The original onsite V=(X²)ᵀ M X²/8 is nonnegative and homogeneous of degree four in **X**. Let K, G and U be period averages of the integrated kinetic energy, gradient energy and potential. Assume bounded X approaching a vacuum, vanishing X·X_x surface terms and decay of stress. Contract the equation with X and integrate over space and one period. Euler's identity gives

    K − G = 2 U.

Averaged momentum conservation gives constant mean longitudinal stress. Finite energy sets this constant to zero, so

    K + G = U.

They imply 2G+U=0, hence K=G=U=0. A subluminal traveling breather in this homogeneous continuum can be brought to rest if the transformed field satisfies these hypotheses. This also excludes a subluminal rigid profile with a static rest frame. The same argument applies to a localized steady state with bounded integrated virial observables and vanishing long-time endpoint terms. It does not exclude a long transient. In three dimensions the spatial virial relation instead involves 3K−G−3U, and a massless 1/r tail can contribute a finite surface term to the contraction equation.

The momentum argument requires spatial translation symmetry in the smooth continuum. A fixed periodic bond pattern, discrete spacing, an inhomogeneous coefficient, or a periodic finite box can change it. There is also a narrower obstruction that survives bond heterogeneity. Sum all field equations over sites and internal labels on a periodic chain and average over a period. The spatial terms telescope. For each positive-weight internal edge, the contribution of the two potential derivatives to the summed force gradient is proportional to

    (X_i−X_j)² (X_i+X_j).

If every field remains positive, zero summed gradient requires equality on all connected internal edges at all times, eliminating a transverse clock. This extends to the line with zero boundary flux. The argument uses the original positive edge weights and a fixed vacuum sign sector. A sign-crossing large excitation is outside it. This explains why simply adding microscopic heterogeneity is a poor strategy for a weak periodic one-dimensional clock.

## Relevant existing solutions

* [R586](../../round586/vacua/report.md) gives exact sign-vacuum waves X=s f for a free wave f with common propagation. A right-moving pulse remains compact at c but has no internal oscillation or rest frame.
* [R727](../../round727/flying/report.md), [R729](../../round729/matched/report.md), [R736](../../round736/rotors/report.md) and [R741](../../round741/boost/report.md) transport phases of finite packets. R741 reaches matched-age ratios within .001 in a balanced static medium, with the boost and tracking trajectory supplied. These runs leave localization open.
* [R493](../../round493/direct/report.md) uses a boosted evolving rest profile. [R494](../../round494/moving/report.md) compares two profile types in direct three-dimensional motion. [R564](../../round564/third/report.md) follows the two stronger profiles after uncontracted phase gradients for up to 2500 using an axisymmetric equation. Its finest .7-gradient motions give phase discrepancies within 196 ppm and slow timing error within .831%. Those calculations supply the same continuum wave speed on every field.
* [R634](../../round634/weak/report.md) and [R662](../../round662/engineered/report.md) provide the strongest motivation to prefer the weaker .407 branch. It retains nearly all central energy to ten million in the radial test, but reaches 1% loss at 51.045M even without added noise under the stated numerical conditions. This is a long-lived candidate with unresolved nonspherical stability.

## New test and CPU measurements

Use R741's ordered 125-field graph and 125-step axial bond sequence. In the two transverse directions supply a uniform coefficient c², where c=.712768189823743 is the R741 harmonic-mean prediction. The reference uses this same coefficient on the axis as well. The cylindrical coordinates are R and z. The radial operator is c²(∂RR+∂R/R), evaluated with the R564 fourth-order regular-axis stencil. Axially use nearest-neighbor divergence of the prescribed bond flux. This is a layered anisotropic model. Only the axial effective propagation is under test. The azimuthal and additional internal w dependence are suppressed.

Interpolate the R494 weak harmonics (`../../round494/moving/weak.npz`) at r′=√(R²+γ²z²)/c. At t=0 the jth harmonic phase is j(4πl/5+ωγβz/c), where l is the internal central label, β=.5 and γ=(1−β²)⁻¹ᐟ². Transform the velocity as γ(∂t′−β∂z′) in the original speed-one coordinates, including the neutral radial derivative. This procedure treats the truncated harmonics as a periodic profile. It lacks the exact tilted history used in R740. The independent kick uses the uncontracted profile with phase .55ωz/c and the original rest quadratures, no neutral kick. At rest, the full input matches R634's sampled transformed field and velocity to 6.7e−16. The data are localized in three dimensions with an extended neutral tail. No pin, damping, moving frame or subsequent drive was used. The solver holds its distant outermost grid points fixed.

At each integer time the centroid of summed k=2 squared amplitude on the symmetry axis determines the position. Interpolate the complex 25-vector at that position. Accumulate the arguments of successive Hermitian overlaps. Fit speed and phase slopes over the last three quarters of the run. At the endpoints also integrate the projected intensity over cylindrical volume with the radial Jacobian. RMS is about the measured center. The ball uses radius 40. These are projected observables, not full energies. Every size, norm and ball entry is final divided by initial.

| Uniform medium, t=300 | Measured v/c | Phase slope | Axial width | Central norm | 3D RMS | Ball |
|---|---:|---:|---:|---:|---:|---:|
| Nonlinear rest | 0 | .407102 | .9992 | 1.0010 | .9996 | 1.0001 |
| Nonlinear boost | .49160 | .354000 | .9762 | 1.0180 | .9937 | 1.0026 |
| Linear boost | .48333 | .366557 | 1.5080 | .5073 | 1.3587 | .8725 |
| Nonlinear kick | .46878 | .359254 | 1.1788 | .9831 | 1.1431 | .8846 |

The boost's measured ratio .869561 differs from √(1−β_meas²) by −.001262. The uncontracted kick differs by −.000850 even though it broadens. Good timing alone is a weak test of a stable object. The coarse CPU spacings h=1, ΔR=2, dt=.2 and duration of only about 17 moving cycles preclude a precision claim. The shorter coarse pilot (`cpu.log`) uses h=1.5 and T=120. Its layered uncorrected boost had RMS ratio 1.351 and ball ratio .540, while uniform had .998 and 1.004. The layered period there is 187.5, much larger than the core.

## Finer test prepared for GPU execution

The axial gradient corrector takes the zero-mean periodic primitive χ of c²/d−1 independently on each label, where d is the axial bond coefficient. Add hχ times a centered derivative of both the smooth field and velocity. At h=.08,.04,.02,.01 this lowers the relative initial axial flux mismatch from approximately 1.581 to .1722,.0861,.0430,.0215. This initial check does not imply improved long-time behavior. The angular symmetry and radial mesh are held fixed. The finest axial spacing h=.02 makes the period 2.5. A refinement of ΔR and longer lifetimes would remain necessary even after an axial pass.

The [frozen test](gpu_protocol.md) compares corrected and uncorrected layered preparations with uniform nonlinear and linearized controls. It asks whether the same moving state exhibits both localization and phase slowdown with the velocity determined by its trajectory. No GPU result is claimed by this CPU pilot. The C++ source has a common CPU and CUDA implementation. At h=.02, T=240 the layered field arrays occupy about 11.56 GB on GPU. Host data and reduced output stream through pipes. The GPU scripts require NumPy and nvcc. See [replay](replay.md).

## Production follow-up

[The GPU experiment](outcome.md) completed all 36 production runs. Its primary conjunction passed.
