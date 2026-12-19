# A small divergence can accompany a large error in the driven wave

**Finding.** The local tensor extension of R304 converges for the leading constraint in the tested smooth waves. Its driven matter amplitude has a nonuniform limit for nearly parallel waves. The issue involves dispersion, angle and coherent duration. Enlarging the volume alone cannot resolve it.

## Measured coefficient

Take an incoming neutral scalar of wave number p=.6, a transverse plus-polarized tensor wave of wave number k=.4 along the third axis, and a crossing angle θ. The second scalar leg is (−.31,.38,.16). Use the R304 component-aware time centering. Frequencies and momenta use units with limiting speed one. Study the perturbative amplitude of the scalar at the summed spatial momentum driven at the sum of the two incident frequencies. Its particular solution is

    V = h:F / D,     D → |p+k|² − (p+k)² = −2pk(1−cos θ).

Inside the norm p and k denote vectors. Outside it they denote lengths. The numerator contracts the specified transverse polarization with the matter vertex. It vanishes as θ², as does the continuum denominator. We only evaluate nonzero angles. This calculation assumes the additional Einstein and matter vertices. V is an intermediate coefficient in a fixed convention. It is not by itself a gauge-invariant observable.

## Independent limit prediction from the free rule

Along an axis the squared frequency for wave number s expands as

    ω² = s² + (A s² + B s⁴)/n² + O(n⁻⁴).

Here n is inverse spacing in model units. Write the neutral dispersion as cos(.8ω/n) = 1 − λ f(λ), where λ is the bond Laplacian eigenvalue. Put K=.20890894205034952. The strong and short links give

    λ = (1+K)s²/(cn)² − (1+K)s⁴/[12(cn)⁴] − .96 K s²/(c²n⁴) + O(n⁻⁶)
    c² = 2f(0)(1+K)/.64
    B = −1/(12c²) + 2f′(0)+f(0)²/3 (`1+K`)²/(.64c⁴).

The common speed correction A cancels in the collinear difference. B = −.06559809. Thus the leading collinear correction to D is B times (1−.6³−.4³)/n² = −.047230625/n². The exact discrete denominator has the same leading coefficient since the sine factors approach one relative to their arguments. At θ=.2/n the continuum denominator is −.0096/n² to leading order. The predicted joint response ratio is .0096/(.0096+.047230625) = .1689230, assuming convergence of the numerator ratio. At n=128 the numerator ratio was .999980879. We derived the numeric quartic coefficient after measuring the sweep. The exponents and predicted failure of uniform convergence were recorded beforehand.

## Results and controls

At n=128 with θ=.2, .2/√n, .2/n and .2/n^(3/2), the respective particular-amplitude ratios were .999716, .963001, .168924 and .001585. In all four cases the normalized divergence was below 2.32 × 10⁻⁶. For θ=.2/n the full two-leg recoil tensor differed from the continuum by 81.45% in the chosen norm. The divergence measures a contraction and can miss nearly transverse errors. There is no singular denominator below 10⁻⁸ in this sweep. Decimal evaluation of the neutral frequency from the bond sine squares agreed on the small denominator within 4.5 × 10⁻¹¹ relatively for θ=.2/n.

## How long does it take to see this?

The stationary amplitude assumes that the forced mode is already prepared. For the finite-time control, start just the forced scalar mode at zero displacement and symmetric zero velocity. Hold the two incoming drives fixed. Denote the natural angular frequency by w, drive frequency by z and time step by H=.8/n. For forcing phase exp(−izT), the exact demodulated linear solution is

    X(T) = V [1 + exp(izT)(−cos(wT) + i sin(zH) sin(wT)/sin(wH))].

This follows by adding the two homogeneous solutions with initial values X(0)=0 and an unrotated first step equal to half the forcing increment. In the continuum replace the sine ratio with z/w. Explicit time stepping through n=16 checks the formula. The larger runs evaluate it directly.

At n=128, θ=.2/n and T=25.6, relative complex error was .00245% and both amplitudes were about 7.83 × 10⁻⁶. At T=25.6 n² the error reached 29.87%, with magnitudes .12748 and .13025. Most of the discrepancy is in phase. This test concerns one driven coefficient with prescribed incoming waves. Nonlinear recoil, wave packet width, initial conditions and the detector could all change the observable effect. It does not imply a measured violation of relativity.

Run sh replay.sh. data.txt columns are angle exponent, n, lattice D, axial D times n², real numerator and response ratios, absolute complex relative response error, dispersion estimate, normalized divergence, relative recoil discrepancy and continuum divergence. times.txt contains n, duration, the two magnitudes, complex relative error and decimal gap discrepancy.
