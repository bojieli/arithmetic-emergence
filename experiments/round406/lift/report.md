# Keeping the single-wave energy while changing counter addition

## One modification

Represent the five counter patterns by signed indices −2,…,2. Ordinary multiplication of waves adds their indices modulo five. Write U(α) for rotating each pattern r by exp(irα). For real cell fields this is an orthogonal matrix. Define

    V_new(X) = [V(X)+V(U(π/5)X)]/2.

Counter translation is an exact symmetry, so U(π/5) may be replaced by U(π), the reflection T that changes only the signs of the ±1 amplitudes. This is the implementation in evolve.cpp. Every original quartic monomial has signed sum 0 or ±5, since no term can reach ±10. The second evaluation cancels precisely the ±5 terms. All sum-zero terms remain, including 1+1=2. This is an imposed continuous symmetry. The arithmetic of the twisted spatial steps remains unchanged. The model no longer has the original complete nonlinear selection rule.

This intervention differs from deleting the charged square in R381. Every configuration containing only the mean and one conjugate pair has identical potential energy before and after this change. This includes arbitrary spatial and cell shapes of that pair. The derivative toward the other pair can change. The quadratic spectrum about a uniform vacuum and the quartic homogeneity giving the R404 conformal metric survive. Thus the change does not cure missing lensing. The R406 finite-frequency obstruction used the original componentwise square and no longer applies.

## Rotating solutions

In the smooth theory take X=Y+√2 u cos(4πz/5−ωt), where z is the counter, the radial functions Y and u have five real x-cell components and y and w remainders are suppressed. The time dependence is a continuous symmetry orbit. The revised potential has no force into ±1 on this ansatz. With B=M₀, C=M₂ and D=M₄ the respective restricted cell Laplacians, define a=(Y²+u²)/2. Products are componentwise and brackets average over x.

    V = 〈a B a + (Yu) C(Yu) + (u²) D(u²)/8〉/2
    ΔY = Y B a + u C(Yu)
    Δu = u B a + Y C(Yu) + u D(u²)/4 − ω²u.

Use regular radial boundary conditions, Y→1 and u→0. The continuous charge is normalized to one per unit action for pattern two, J=ω∫〈u²〉. Pattern one has half weight. The lower free energy per charge is the second species gap m≈0.415627 because twice the first gap exceeds m. This comparison allows free waves in either counter pair. In the scalar vacuum sector the charge is zero.

solve.py continues from weak profiles using ω=m−3b²/t_b. Here b is a continuation parameter, distinct from the launch amplitude used elsewhere. For b=1 and 1.2 the two energies are 15.70235 and 18.07553, respectively 1.604% and 2.220% below mJ. The independent tail charges agree with those energies within 2×10⁻⁸ for the refined solver. See results.txt for sensitivity to radius and tolerance. Below-threshold energy excludes complete dispersal into vacuum linear waves at fixed charge. It permits other bound states, splitting, mixed channels and radiation. The profiles are numerical boundary-value solutions, without a rigorous existence or stability theorem.

## Direct replay and perturbation

We evolved all 25 real fields in this invariant radial sector with the original and revised forces using identical starts. No rotation was imposed during evolution. In 800 time units the largest normalized amplitude of the initially empty first pair was 0.239 and 0.277 in the original rule and below 3×10⁻¹⁴ in the revised one at dr=.25 and dt=.05. The normalization is the spatial RMS norm of the initial sine quadrature inside radius 80. With an initial 0.001 relative contamination it stayed below 0.00112 in both revised trials. In the unperturbed revised rule final phase offsets were 0.00330 and 0.00172 radians. At dr=.5 halving dt from .1 to .05 cut both offsets by approximately four. This is consistent with temporal error. The original rule accumulated 3.98 and 7.00 radians of phase offset. It was not initialized at one of its own stationary solutions.

scores.txt gives initial and final R80 energies divided by unperturbed total energy, their peak-to-peak range, maximum first-pair amplitude, normalized final field deviation, final unwrapped phase offset and maximum absolute projection-amplitude error. The perturbed field error uses the perturbed initial coordinates in the template. Only the unperturbed tests estimate discretization error against the pure orbit.

## Stability beyond this radial subspace

For the full 625-component cell, perturbations separate by the y and w remainders. For y label j the x and counter block is 25-dimensional. At the real rotating profile X, the primitive Hessian is

    Bⱼ = diag(X) Mⱼ diag(X) + diag(M₀ X²)/2.

Here Mⱼ acts on x and counter with a y phase 2πj/5, unlike the five-dimensional matrices above. T fixes X. Average Bⱼ and T Bⱼ T, then subtract ω²Q where Q has eigenvalues r²/4 on the signed counter harmonics. Include the radial negative Laplacian and angular barrier ℓ(ℓ+1)/r². This is the Hessian of the rotating energy with the velocity square minimized. For fixed charge, only the uniform y,w spatial monopole receives the additional positive rank-one form 4ω²|QX〉〈QX|/〈X,QX〉 using the volume inner product. It follows by differentiating J²/(2〈X,QX〉) twice. At nonzero w the primitive Laplacian adds a positive scalar shift. Its smallest nonzero value at j=0 must be checked separately because the rank-one correction is absent there.

Initial continuum samples produced small negative shifts of the exact phase zero mode on the second-order radial mesh. mesh.py solves for the stationary profile again on the same mesh before counting negative eigenvalues by block elimination. The phase residual is below 2×10⁻¹³. For b=1,1.2 and spacings .5,.25,.1, there were no eigenvalues below −10⁻⁹ in the constrained radial block and one below +10⁻⁹. The translation sector ℓ=1 had no negative count. Higher ℓ add a positive barrier. Both inequivalent nonzero y phases passed at +10⁻⁷. w.py separately checks the smallest nonzero w for j=0. Other w shifts add positive forms to the corresponding blocks. mesh.txt and w.txt are finite-radius, floating-point tests. The massless sector has no uniform spectral gap in infinite volume.

## A failure that radial evolution conceals

The continuation scan in continue.txt found a negative y=1 direction at b=1.6 through 1.8, absent at 1.5. The radial charge-constrained test continued to pass. A negative energy direction alone is insufficient to prove instability. eigen.py therefore includes the Coriolis term 2ωA δX_t, with A the skew rotation generator, A²=−Q. At dr=.5 the real positive rates from the linearized equations were 0.015485, 0.030996 and 0.041801. See eigen.txt for dr=1 and eigenvector residuals.

We tested the corresponding disturbance using the full 125-component nonlinear equations with w independent, all y values and radial physical symmetry. The eigenvector was computed to radius 90 and extended by zero. The nonlinear run used radius 300 and included the rotation velocity. Two perturbation amplitudes at each of five profiles gave rates 0.01539, 0.03084 and 0.04164 from the slope of the logarithm of the y-dependent norm over times 40–180. Smaller-charge controls at b=1.2 and 1.5 did not grow. By time 200 the three unstable perturbations had grown about 22, 477 and 4,136 times for the larger seed. rates.txt records both halves of the slope fit and the endpoint ratio. This is a counterexample to inferring stability from radial survival, low energy per charge or a clean phase signal alone.
