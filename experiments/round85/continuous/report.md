# Does the 3,680-site resonance survive in continuous time?

**It disappears in the continuous-time linearization around the retuned alternating state.** A different instability survives. Increasing the true peak amplitude moves the lower spectral edge upward and destabilizes sufficiently long waves. Decreasing it stabilizes those modes and screens the static response. The sign matters.

At three parts per million in either direction a sine with period 3,680 remains bounded. With unit initial displacement and zero velocity at the carrier peak its amplitude stays below 1.16 at every time in the linearized equation. On the [eight-tick orbit](../../round82/resonance/report.md), the corresponding nonlinear sine measurements at that period increased more than a thousandfold. The orbit, clock and preparation differ between these tests. We hold the spatial graph fixed. This is a comparison of models, not a convergence test for a sequence of discrete launches.

## What changes when time is continuous?

Let the positive spatial Laplacian have maximum eigenvalue C = 15, with alternating eigenvector σ. The unforced carrier is σU(t), with positive peak A. The following equations use the ideal logarithmic law. Its derivative at a zero crossing has an integrable singularity.

    U″ + (16 − 0.2 ln |U|) U = 0
    H = −d²/dt² + Q(t),     Q = −0.8 + 0.2 ln |U|
    (λ − H)v = j

Here λ is the spatial eigenvalue of the perturbation, and j is additive forcing. With d the time from zero crossing to peak, Q has period P = 2d. Denote by p the lowest P-periodic eigenvalue of H. Its eigenfunction is positive and couples to constant forcing. The mean response to a unit stationary drive near the pole has the form

    χ(λ) = ⟨y⟩² / [⟨y²⟩ (λ − p)] + O(1).

The first temporal band is [p,15]. In fact U′ solves HU′ = 15 U′ by differentiating the carrier equation. It has a Neumann condition at zero crossing and vanishes at peak. U solves HU = 15.2 U with the complementary boundary conditions. Both are node-free inside the quarter, hence the corresponding first two antiperiodic eigenvalues are 15 and 15.2 by reflection and the one-dimensional oscillation ordering, as in [round 72](../../round72/topband/report.md). For p < λ < 15 all solutions of the homogeneous linear equation are bounded. At simple edges a second solution can grow linearly. For λ < p there is exponential growth in a generic perturbation.

In particular the carrier tangent U′ has multiplier −1 over P, hence +1 over the full orbit. Varying the peak changes the period of an autonomous continuous oscillator. The discrete amplitude oscillation with nonzero phase per orbit, which supplied the pump in round 82, is absent here.

## Sign and size of the pole shift

Write s = 0.2 ln A and U = A sin θ on the increasing quarter. Energy conservation gives

    dt = dθ / √R
    R = 16.1 − s + 0.2 tan²θ ln(sin θ)
    Q = s − 0.8 + 0.2 ln(sin θ).

The nodeless periodic ground state restricts by reflection to the quarter with both derivatives zero. The normalized quotient in this fixed angular domain is

    p = min ∫[√R y_θ² + Q y²/√R] dθ / ∫[y²/√R] dθ.

Normalize to ⟨y²⟩ = 1 using the time mean on the quarter, and let E = ⟨(dy/dt)²⟩. The form depends smoothly on s while R is bounded away from zero. Differentiating the simple stationary quotient, using ∂R/∂s = −1 and ∂Q/∂s = 1, gives

    dp/ds = 1 + ½ ⟨[(Q − p)y² − (dy/dt)²]/R⟩.

We bound it on 100 ≤ A ≤ 130. With b = 16 − s > 15 we have b ≤ R ≤ b + 0.1. The function R decreases because the derivative of x² ln x/(1−x²) has the sign of 2 ln x + 1 − x² for 0 < x < 1. Thus Q and 1/R both increase. Their covariance under the positive probability weight y² dt/d is nonnegative, and ⟨(Q−p)y²⟩ = −E. It follows that dp/ds ≥ 1 − E/15.

For explicit numerical bounds let μ be the time mean of Q and S its standard deviation. The angular mean is μ₀ = 0.2 ln(A/2) − 0.8 and the angular variance is 0.04π²/12. These follow by integrating the cosine series of ln(2 sin θ), whose coefficients at 2n are −1/n. The normalized time density relative to uniform angle varies from one by at most √(15.1/15) − 1. Consequently S < 0.184, |μ−μ₀| < 0.00061 and d < 0.406.

Since y is positive, its normalization gives some point with y = 1. Cauchy–Schwarz implies |y−1| ≤ d√E. The constant trial function gives p ≤ μ. Therefore

    0 ≤ μ − p ≤ 2 S d√E − (1 − S d²) E.

The quadratic bound gives E < 0.024 and μ−p < 0.0058. To upper-bound the derivative, replace 1/R in the exact formula by its minimum plus the residual of size at most 0.1/(15·15.1). The minimum term and residual kinetic term are nonpositive. The possible positive residual is bounded by ½ · 0.1/(15·15.1) · (1+d√E)² · (S+μ−p). Combining,

    0.998 < dp/ds < 1.00005.

The mean bounds imply p < 0 at A = 101 and p > 0 at A = 129. Thus a unique critical peak A* exists in this interval. The slope bounds apply for all tested offsets. They establish the sign without relying on the numerical value of the fitted root. The same proof bounds the ratio p/[0.2 ln(A/A*)] at every noncritical point of the interval.

## Spectrum at the measured wavelengths

The first axial sine has λ = sin²(π/N) + 4 sin²(5π/N). The onset occurs at p = λ. Numerically A* = 109.29854844 and the local slope gives p ≈ 0.19999752 ln(A/A*). The computed residue at the pole is 0.99999442.

* For N = 3,660, λ ≈ 0.0000744143. The critical offset is +372.145 ppm.
* For N = 3,680, λ ≈ 0.0000736076. The critical offset is +368.110 ppm.
* For N = 6,000, λ ≈ 0.0000276897. The critical offset is +138.460 ppm.

All first-sine trials at −1000, −100, −3, 0, +3 and +100 ppm are inside the first band. At +1000 ppm all three grow, with exponents 0.0112021, 0.0112380 and 0.0131229 per unit model time, respectively. The spatially uniform mode grows for every positive offset, even when the first sine is stable. At exact tuning this uniform mode is marginal. The λ = 15 mode remains at the upper edge for every tested peak.

At any sufficiently small fixed positive offset ε, the onset for the axial sine is roughly N = π√(101/(0.2 ε)), from the small-wave-number expansion. At +3 ppm this is about 40,760 sites. This broad long-wavelength instability is distinct from an isolated narrow resonance.

## All-time displacement bound

A stable transfer matrix can amplify particular initial data even when its eigenvalues have modulus one. To bound that possibility, write the quarter matrix from zero crossing to peak as F = [[a,b],[c,e]] in displacement and velocity coordinates. Time reflection and det F = 1 give the peak-to-peak matrix over one coefficient period

    M = [[ae+bc, 2ab], [2ce, ae+bc]].

Here successive peaks have opposite sign. In the interior of the first band put cos θ = ae+bc. From initial data (1,0) the successive peak displacements are cos(nθ) and the velocity magnitude is bounded by β = √|ce/(ab)|. Between peaks the integral equation for the displacement and Gronwall's inequality give

    |v(t)| ≤ (1 + P β) exp[P² (√⟨Q²⟩ + λ)].

For the stable tested sines the preceding slope bound yields 0 < λ−p < 0.00028. From the angular bounds √⟨Q²⟩ + λ < 0.191. On a quarter let J = 0.191 d² and B = exp(J). Applying the integral equation to the two basis solutions gives absolute displacement at most B and dB respectively. Hence a ≥ 1−JB, b ≥ d(1−JB), |e| ≤ 1+JB. For the λ = p solution initially equal to (1,0), the derivative at the far endpoint vanishes and its displacement is at least 1−JB. Integrating its Wronskian with the λ solution yields |c| ≤ (λ−p)dB²/(1−JB). Thus β < 0.019 and the all-time displacement bound is below 1.16. Direct quadrature gives a worst evaluated bound of 1.14101. These bounds assume zero initial velocity at the peak. They need not hold for arbitrary initial phase or for the nonlinear problem.

## Computation and replay

The [protocol](protocol.md) preceded the numerical run. The independent solver integrates the two fundamental columns using three-node Gauss collocation with θ = πx⁶/2, 0 < x < 1. It shoots for the far-end Neumann condition c = 0, with Newton scaling from the integrated squared solution. The sensitivity formula above uses unnormalized solutions divided by their squared norm. A centered step of 10⁻⁵ in s gave derivatives differing by at most 1.6 × 10⁻¹¹ at the finest resolution. The 512 versus 1024 quarter meshes differed by less than 5 × 10⁻¹⁶ in p and full trace and by less than 2 × 10⁻⁹ ppm at the reported thresholds. These are convergence diagnostics, not certified enclosures of numerical error. For the oscillatory modes the frequency is arccos(half trace)/P. For an unstable mode the exponent is arccosh(half trace)/P. An unused rate or displacement bound in the JSON is zero. N = 0 denotes the spatial mean.

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `shasum -a 256 -c replay.sha256`. The script needs Python 3.10 or newer and a C++17 compiler. The byte comparison is machine dependent. All files are local and require no GPU.
