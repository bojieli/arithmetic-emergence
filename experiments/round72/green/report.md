# A conditional inverse-distance response on the three-dimensional checkerboard

**A tuned periodic linear response has the expected three-dimensional inverse-square radial gradient over an intermediate range.** On a cube of physical side 640 the largest relative discrepancy was 4.39% across the three specified directions and radii 12, 24 and 48. The comparison used an analytic coefficient with no fitted amplitude. A single uncompensated point source has no periodic solution at that tuning. Switching on a compensated source from rest also leaves persistent time-dependent modes.

This is a Green function of a spatially extended oscillating background under an externally imposed additive drive. The tested gradient is a difference of the measured scalar. The experiment supplies no law coupling it to the motion of a second object, no sign of attraction and no universal source strength.

## The background and exact temporal inverse

We use the all-axis sign pattern of [the companion study](../topband/report.md) on three even cycles of N microscopic sites, spacing a=0.2, side L=Na. N is divisible by ten. A y step shifts the internal counter by x modulo five. We drive and observe values uniform in that counter. A unit point source here refers to the neutral scalar channel. The total integral of its positive part before compensation is one in the three spatial coordinates. The inverse is for the supplied three-dimensional lattice. It cannot identify a dimension from the existence of a pole alone.

The positive spatial Laplacian weights unit hops by ¼ and fifth hops by one on each axis. Let wᵢ multiply both weights on axis i. The eigenvalue at integer Fourier index n is

    λ(n) = Σᵢ wᵢ [4 sin²(5πnᵢ/N) + sin²(πnᵢ/N)].

For Σ wᵢ=3 the checkerboard (−1)^(x+y+w) has λ=15, since both step lengths are odd. The ordinary long waves have λ ≈ 1.01 Σ wᵢ kᵢ² with kᵢ=2πnᵢ/L. The carrier alternates in sign in space. Its squared amplitude is spatially uniform, allowing exact separation in the linear variation.

For the discrete half-cycle of four ticks, write the scalar sequence A, rA, −rA, −A and then its negative. Consecutive copies of the peak have equal value across the reflection point. With D=dt⁻² the recurrence reduces to

    (1−r)D = 16−0.2 log A,
    2+r−1/r = −0.2 log(r)/D.

We solved these scalar equations independently. The tangent obeys δₜ²v + [λ + 0.8−0.2 log|U|]v = source. The static observable is the temporal mean of a four-tick periodic particular solution. Reflection reduces the four temporal values to (u,v,v,u). The response to unit forcing in this subspace is the average of the two components of (λI−H)⁻¹(1,1), with

    H = [[D−0.8+0.2 log A,        −D],
         [−D,                     D−0.8+0.2 log(rA)]].

Let p < b be its eigenvalues and Z = ½+D/(b−p). Direct inversion gives

    χ(λ) = Z/(λ−p) + (1−Z)/(λ−b).

Tuning p=0 gives dt=0.196715678673104, A=84.79449546, r=0.41521184, b=51.68381423 and Z=0.999997108. This changes the original dt=0.2. The source couples almost entirely to the lower periodic eigenmode. The carrier and the responding spatial mode are distinct. No damping condition is imposed.

## Which inverse exists?

At p=0, χ diverges for spatially constant forcing. The overlap with the null eigenvector is nonzero because Z>0. We therefore use the source a⁻³δₓ₀ − L⁻³ and set the output spatial mean to zero. The time-averaged field at grid index j is

    G(j) = L⁻³ Σ_{n≠0} exp(2πi n·j/N) χ(λ(n)).

This convention removes all temporal components of the uniform spatial mode. A free homogeneous periodic null mode would otherwise leave the absolute mean ambiguous. At p<0 the inverse also exists for a bare point. For example on side eight at p=−0.01, including the zero mode shifts the potential uniformly by χ(0)/8³ = 0.19531194, while the measured radial difference is unchanged.

For equal weights and physical radius R, the infinite-volume small-momentum prediction is G≈C/R and −∂ᵣG≈C/R², where C=Z/(4π·1.01). This follows by Fourier inversion of Z/(1.01|k|²). We measure the radial projection of the negative centered gradient with step a in each component. In results.json the key force_ratio denotes this gradient divided by C/R², with no physical force postulate.

## Volumes and directions

The [protocol](protocol.md) target was 5% for the normalized gradient. The measured ratios on N=3200 were

    Direction            R=12       R=24       R=48
    (1,0,0)              0.97089    1.00101    0.99854
    (3,4,0)/5            1.04387    0.99979    0.99819
    (1,2,2)/3            0.96201    0.99897    0.99808

All nine checks pass. The first direction at R=2 gave only 0.106, so small separations are strongly affected by the stencil. The raw zero-mean potential on axis at R=48 is only 0.7882 times C/R even on this large cube. The additive periodic correction matters more for the potential than for its gradient. At fixed R=24, increasing the side from 80 to 160, 320 and 640 changes the axial gradient ratio from 0.8566 to 0.9861, 0.9994 and 1.0010. At fixed R/L=0.15, the same side sequence gives 0.9558, 0.9861, 0.9853 and 0.9850. Enlarging the box at fixed fractional distance retains an image effect.

## Controls

**Unequal axes.** Taking weights (0.5,1,1.5) preserves the checkerboard eigenvalue. A change of Fourier variables gives the infinite-volume gradient ratio along unit vector e as 1/[√(w₁w₂w₃) √(Σ eᵢ²/wᵢ)]. At R=48 the measured three axial ratios 0.8180, 1.1534 and 1.4124 track predictions 0.8165, 1.1547 and 1.4142. Tuning the temporal pole alone does not enforce isotropy.

**Detuning.** At dt=0.1966507359653 the self-consistent four-tick orbit has A=80.65904 and p=−0.01. The infinite-volume prediction acquires exp(−R/ξ) in the potential and (1+R/ξ)exp(−R/ξ) in the gradient, ξ=√(1.01/0.01). At R=24 and 48 the axial ratios are 0.31184 and 0.04880 versus predictions 0.31104 and 0.04868. The clock step and background amplitude change together in this comparison.

Detuning in the other direction to p=+0.01 gives a homogeneous four-step trace 2.00620, implying growth. At the original dt=0.2 the four-tick solution has A=997.926, p=0.49309 and trace 2.32342. Direct finite sums can return numbers if no λ equals p. Their interpretation is restricted by the instability. At the original step, 7, 39 and 171 spatial Fourier modes lie below p on N=40,80,120. No claim is made about all possible orbits at the original step.

**Turning on the drive.** As a separate follow-up we iterated the linear forced recurrence from two zero slices. For unit forcing in the tuned uniform mode, the means over four-tick blocks 32, 64 and 128 are 307.2, 1248.3 and 5032.6, consistent with quadratic secular growth. Compensation removes that drive. For a unit input on the lowest nonzero axial mode of the largest box, the periodic answer is 10272.6. Means over blocks 128, 512 and 2048 are 4634.9, 17209.5 and 20364.4. In this undamped, stable nonzero mode the mismatch to the periodic initial data contributes a persistent homogeneous oscillation. A periodic inversion does not predict relaxation after a source is switched on. These unit-input numbers are linear susceptibilities, not a nonlinear evolution with such large fields.

## Numerical checks and replay

Run `python3 run.py` using Python 3 and a C++17 compiler. The code uses CPU only. It does not load the companion study's results. The three-dimensional transform is evaluated without allocating the cube. Write (λ−p)⁻¹ as the integral of exp[−t(λ−p)] for nonzero λ at p=0 or for all modes at p<0. The heat kernel factors into three exact one-axis Fourier sums. For the upper pole use λ(n+N/2)=15−λ(n) with the shift along all axes. This gives a checkerboard factor and a decaying mass term b−15. Subtract the uniform term for each pole in the compensated calculation.

A trapezoidal integral in log t starts at −43 and runs through at least 60 decay times up to one quadrature step, using the slower of the spatial and detuning scales. The first implementation truncated the unprojected detuned zero mode too early on the small box. The direct sum exposed that discrepancy and the final integration uses its actual decay scale. Halving the step from 0.08 to 0.04 at N=1600 changed the normalized gradient by at most 1.1×10⁻¹². An independent direct three-dimensional Fourier sum at N=40 inverting the two-by-two matrix matched the heat calculation at the tested points and gradient to within 1.6×10⁻¹³ absolute error, including detuning. Two CPU executions reproduced results.json byte for byte.
