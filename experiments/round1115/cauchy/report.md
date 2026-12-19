# R1115 · Why axial contraction differs from a boost

**An axially contracted Gaussian is a boost of the rigid carrier ansatz. That carrier does not solve the field equation.** A Lorentz transformation of the actual evolving rest solution changes the initial field by 2.94% in spatial RMS at speed .2 and 6.61% at .3. The omitted scalar mean dominates. A rest-only, local expansion predicts that change to about 3% and 8% relative accuracy respectively. An independent retarded-source calculation predicts the resulting early scalar error in [R1107](../../round1107/strain/report.md) with 1.3% RMS discrepancy at each speed. The scalar timing proxy alone misses the accumulated phase.

## Exact obstruction and correct initial slice

Use the five-field positive chirality restriction of [R1103](../../round1103/moving/methods.md) in speed-one units. Write B(R)=A exp(−R²/(2W²)), A=.009208151015845567, W=70, θ=2πy/5 and m²=(1−cos(2π/5))/4. The isolated rest solution u=X−1 has initial displacement B cos θ and derivative mB sin θ. At lab time zero define Z=γz, T=−vZ, R=√(ρ²+Z²). A boost of the exact rest trajectory prescribes

    u_lab(ρ,z) = u(R,T),
    p_lab(ρ,z) = γ [u_T(R,T) − v(Z/R) u_R(R,T)].

The spatial derivative here is taken at fixed rest time, before sampling the tilted slice. Time reversal combined with y→−y mod 5 supplies negative times. Replacing u by B(R)cos(θ−mT) reproduces R1107's axial launch exactly, including the advection in momentum. At z=0 the two prescriptions coincide. Away from that plane they need not.

A pointwise proof follows from the field equation at T=0. For the mean d of u, d=d_T=0 while d_TT=−m²B²/2 exactly. The graph term averages to the product of two first harmonics and the cubic average vanishes. Consequently near z=0 the missing displacement is −m²B²v²Z²/4 + O(Z⁴) in the mean and the missing lab velocity is γm²B²vZ/2 + O(Z³). R1107 sets both to zero everywhere. This proves inequivalence for all nonzero speeds and A. The [integrated identity](../../round1107/strain/mass.md) provides a second check. The moving-frame energy coincides with rest E₀ but the remaining longitudinal momentum is v(C−E₀) ≠ 0. A true boost of a spherical isolated solution would give zero momentum in that frame. The residual in invariant mass is small because it is quadratic in the discrepancy.

Even the free Gaussian has ∇²B ≠ 0, so its first harmonic diffracts. R1112's [counter-rotation check](../../round1112/local/report.md) illustrates why the negative-frequency part of the evolving rest solution cannot be recovered by moving the carrier alone. The continuum boost does preserve the complete rest history at the nominal observer, including that component. Damping, finite boundaries and discrete evolution are separate sources of error.

## Rest-only local expansion

At first order in diffraction and second order in peak amplitude, use the initial acceleration of the mean S=−m²B²/2 and retain the rotating forced terms for the other harmonics. Write u=d+2 Re[q₁ exp(iθ)+q₂ exp(2iθ)]. A driven oscillator with zero initial data and unit driving exp(−iωT) has response

    K(ω,λ,T) = [exp(−iωT)−cos(λT)+i(ω/λ)sin(λT)] / (λ²−ω²).
    K(m,m,T) = i[T exp(−imT)−sin(mT)/m] / (2m).

Add the following to the axial ansatz before transforming its partial derivatives.

    d  = ST²/2
    δq₁ = (∇²B/2) K(m,m,T)
    q₂ = −(m²+m₂²/2)(B/2)² K(2m,m₂,T)
    m₂² = [1−cos(4π/5)]/4.

This keeps the carrier phase to all orders in T. The terms omit spatial propagation of the induced modes and their backreaction. In particular, q₂ is needed for the initial velocity even though its contribution to field power is small. [Code](jets.py) and scores (`verify.log`) use tensor quadrature over rest radius to 600 and polar angle. RMS ratios use the three-dimensional volume measure and all five field components. Fractions in the middle column use squared norms. Errors of the local expansion divide by the original mismatch.

| v | Rigid mismatch field / velocity | Scalar share field / velocity | Remaining after scalar alone | Remaining after all three |
|---|---:|---:|---:|---:|
| .2 | 2.938% / 1.440% | 95.56% / 58.02% | 21.33% / 64.85% | 3.36% / 2.83% |
| .3 | 6.613% / 2.005% | 98.41% / 63.14% | 14.71% / 61.01% | 7.62% / 6.48% |

## Early prediction in the available axial histories

The axial ansatz starts the scalar from zero on the lab slice, which in the rest frame switches on the source on T=−vZ. In a rigid approximation take S above as static after that switch. At rest axial coordinate zero and transverse radius b=10, integrate over retarded distance ℓ and cosine μ to the z axis. A source at Z=ℓμ can reach the detector by age s if s−ℓ≥−vℓμ. The azimuthal average of the Gaussian uses the modified Bessel function I₀. The difference from the stationary launch is

    δd(s) = −m²A²/4 ∫_{−1}¹ dμ ∫_s^{s/(1−vμ)} ℓ exp[−(ℓ²+b²)/W²]
                                           I₀(2bℓ√(1−μ²)/W²) dℓ.

The signed integral over s from zero to infinity vanishes because the change in turn-on time is proportional to μ while the weight is even. Initial acceleration is more negative, predicting a change of sign. These tests were [specified](protocol.md) after the late clock results but before evaluating the early discrepancy. Neither the simulation histories nor a fit enter the prediction.

| v | Minimum predicted / measured | Maximum predicted / measured | Lab times of extrema, both | Relative RMS error |
|---|---:|---:|---:|---:|
| .2 | −143.58 / −143.57 | +102.93 / +101.94 | 50, 123 | 1.29% |
| .3 | −323.54 / −323.53 | +223.47 / +221.22 | 50, 126 | 1.34% |

Mean differences are in millionths of unit vacuum. Measured histories and predictions (`retarded.log`) use lab t=0–400, comparing rest at s=t/γ. The actual integrated scalar differences at 400 are −.000247 and −.000558, against minima −.00676 and −.01504. Phase differences divided by m end at +.00393 and +.00335. The scalar alone misses this sign. In [R1109](../../round1109/isolation/report.md) the isolated .2 axial maximum long-interval inverse error is already about 14 ppm. There is no inference from exact initial-data inequivalence to a required improvement at a finite timing tolerance. [R1117](../../round1117/tilt/protocol.md) tests that distinction by evolving the corrected slice.

## Reproduction and scope

Run `sh build.sh` to generate rest.bin from [radial.cpp](radial.cpp). The rest evolution uses classical RK4 at h=.5 and dt=.025 with a fourth-order radial Laplacian, even reflection at the origin and outer boundary at 960 beyond the continuum domain of dependence. Save deviation only, little-endian binary64 in C order [729,605,5], sampled at T=0…182 by .25 and R=0…604 by 1. [tilt.h](tilt.h) interpolates eight points per axis and differentiates the polynomial, reflecting across zero radius and exchanging labels for negative times. It returns exact vacuum beyond rest radius 600. The discarded outer Gaussian is exponentially small but nonlinear radiation may also reach this radius. The prescription is for |v|≤.3, chirality +1.

Run `sh verify.sh` for CPU repeatability and the local expansion, and `../../round408/clocks/.venv/bin/python -B retarded.py` for the early comparison. Halving the integration step and mesh changes the launch by less than 6×10⁻¹⁰ in relative RMS at fixed table sampling. This tests integration convergence, leaving interpolation and cutoff errors separate. CUDA snippet (`cuda-init.txt`) and the [real launch](../../round1117/tilt/tilt.cu) use the same reader. The prescription requires the rest solution, its time unit, an imposed speed, and access to spatial initial data. It gives no spontaneous preparation rule.
