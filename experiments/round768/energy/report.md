# R768 — Active charge, launch energy and the outgoing pulse

**The empty scalar signal divided by initial energy depends on the preparation.** At D=200 in the layered medium with h=.04, W gives .98460 and M .96312. The two empty signals scale more closely with the original nonzero-tail reference than with the actual energy launched after removing that tail. In the uniform control, subtracting the energy in the outgoing scalar pulse from the launch energy accounts for most of the difference for both unit profiles. Changing the amplitude shows why this agreement need not persist. Even at vanishing amplitude, freely dispersing massive modes give a speed-dependent deficit.

This is a retrospective comparison with [R759](../../round759/zero/report.md), [R762](../../round762/emission/report.md), [R763](../../round763/source/report.md) and [R764](../../round764/composition/protocol.md). The radiation and spherical checks were added after seeing the initial discrepancies. All energies use the mean over 125 internal labels.

## What to normalize

Use the original potential V=⟨X² L X²⟩/64, L the four-hop primitive Laplacian on the W-uniform reduction. Here W in the names of the two profiles means weak. Put H=1−⟨X⟩, f=⟨∇V⟩ and Y=X−1, with gradient taken in the cell-average convention. In the homogeneous smooth theory H_tt−c²ΔH=f. Its retarded Green function gives a stationary monopole rH=∫f d³x/(4πc²). The energy density is

    e = ½⟨Ẋ²+c²|∇X|²⟩ + V.

As in [R680](../../round680/charge/report.md), spatial dilation plus the quartic Euler relation give

    S−E = dA/dt,       S=∫f,   E=∫e,   A=∫⟨(Y+x·∇X)Ẋ⟩.

Indeed the two time derivatives on the right separately give 2K−2G−4V_int+S and −3K+G+3V_int. These formulas assume vanishing surface terms. A finite aperture needs its stress and flux terms. A localized periodic clock with bounded A, integrable energy and adequate decay therefore has average S=E. The spatial factor c² cancels from this identity, but remains in the monopole. With the runs' convention H=cQ/D, compare

    Q_obs=D H/c,      Q_E=E/(4πc³),      Q_obs/Q_E=4πc² D H/E.

Here c=.7127681898 and 4πc³=4.5504547. A signed scalar source, inertial response to applied force and total initial energy are distinct measurements. The virial theorem constrains the integrated source under its assumptions. A remote detector averages a retarded source, which is different even at the same nominal retarded time. The structured layered model does not itself have smooth spatial dilation symmetry.

## Independent integration

[check.py](check.py) reads the profile construction and bond files of R764, subtracts each internal mean for both arrays and applies the 80–96 taper in physical radius. The energy is evaluated separately from the evolution code and from the original tail. For launch factor α each positive-direction graph edge contributes α²(uᵢ−uⱼ)²[2+α(uᵢ+uⱼ)]²/64 to the graph sum before division by 125, with u the unit mean-free displacement. Write the resulting coefficients as V₂,V₃,V₄. K and G scale as α². The integrated instantaneous source in the same units is 2α²V₂+α³V₃. At unit launch this gives .91325 for W and 1.55212 for M, both above the energy values.

A radial integration in s=r/c is checked against a cylinder at the actual axial h and radial spacing 2, then radial spacing 1. The cylinder uses centered fourth-order radial slopes with even reflection and the leading axis quadrature correction, and exact axial edge costs dⱼ[(uⱼ₊₁−uⱼ)/h]²/2. It estimates physical launch energy without assuming an exactly conserved Hamiltonian for the radial stencil or leapfrog. Centers sit at an integer number of material periods. Pair data sum two disjoint launch energies. For a single body at h=.04, radial spacing 2, the integrated results are

| Profile | K | V₂ | V₃+V₄ | transverse G | uniform axial G | layered axial G |
|---|---:|---:|---:|---:|---:|---:|
| W | .437811 | .456576 | .000182 | .003978 | .001989 | .003717 |
| M | .698509 | .775734 | .001525 | .015283 | .007641 | .014282 |

| Profile | uniform Q_E | layered Q_E | layered E | original Q from tail |
|---|---:|---:|---:|---:|
| W | .900535 | .902263 | 4.10571 | .887964 |
| M | 1.498692 | 1.505332 | 6.84995 | 1.445843 |

Compared with the smooth sphere the uniform cylinder differs by 3.3 and 17.2 ppm respectively. Halving the radial spacing reduces these to .14 and .93 ppm. Halving h from .08 to .04 at radial spacing 2 changes either energy by under .05 ppm. These are integration checks, separate from trajectory error.

The launch omits the material cell corrector. Each label sees arithmetic mean d̄=.9495, harmonic mean c²=.50803849. The raw smooth axial slope costs d̄ times half its square on averaging. Minimizing among slopes with this prescribed mean would give slopes proportional to c²/d and cost coefficient c². For a radial launch the axial fraction of the isotropic G is 1/3, hence the extra cost is (d̄/c²−1)G/3=.289651 G. Direct bond integration confirms .192% of total smooth energy for W and .443% for M. It is a real energy cost of the launch. Whether it escapes rapidly into material modes needs a separate measurement.

## Remote comparisons

[compare.py](compare.py) evaluates the 390–440 means with no fitted factor. W emits toward the left and M toward the right in R764. The R762 W source emits toward the right. The first two data columns below use the empty probes in R764. The occupied columns use the paired fields after subtraction of the isolated receiving body, listing the emitting profile.

| medium, D | W empty / Q_E | M empty / Q_E | W into M / Q_E | M into W / Q_E |
|---|---:|---:|---:|---:|
| layered .04, 200 | .984597 | .963120 | .886611 | .941140 |
| layered .04, 240 | .983745 | .963244 | .920472 | .946576 |
| layered .08, 200 | .979406 | .963338 | .889459 | .942793 |
| layered .08, 240 | .985608 | .963482 | .919751 | .947660 |
| uniform .04, 200 | .986366 | .967019 | .887149 | .944591 |
| uniform .04, 240 | .985314 | .967066 | .921265 | .950034 |

At .04 layered D=200, the empty M/W ratio is 1.6320 versus the launch energy ratio 1.6684. The W signal striking a second W in R759 gives .96338–.96353 at 200 and .96690–.96697 at 240, versus the isolated R762 values .98461 and .98372. Occupation introduces significant receiver dependence. Earlier 350–389 windows at 240 still include the front. See all values (`results.txt`).

| W amplitude | layered .08 D=200 | layered .08 D=240 | uniform .04 D=200 |
|---|---:|---:|---:|
| .25 | .98895 | .98865 | .99118 |
| .5 | .98835 | .98785 | .99040 |
| 1 | .98462 | .98391 | .98637 |
| 1.25 | .98047 | .98046 | .98206 |

These ratios use the rightward R762–763 direction throughout, with V₃ and V₄ included. Quadratic amplitude scaling alone leaves a measurable profile and amplitude dependence.

## Energy carried outward by the scalar pulse

For an outgoing spherical H=cQ(t−r/c)/r in a homogeneous exterior, the scalar energy flux across a sphere is −4πr²c² H_t H_r. In units 4πc³ this is

    Q̇² + (c/2r) d(Q²)/dt.

The second term builds the exterior static field. Only R=∫Q̇²dt is the radiated part reaching infinity. [escape.py](escape.py) estimates it through t=440 from an empty probe using the sum of squared unit-sample differences. A centered five-point derivative and an 11-point cubic least-squares derivative check sensitivity. This estimate assumes spherical emission, a quiet exterior and negligible incoming wave. A single direction in a layered medium cannot measure total radiated energy without additional assumptions.

At D=200 uniform .04, W gives R=.012322 and M .049380. The fractional residual (Q_E−Q_obs−R)/Q_E is −49 and +33 ppm for the standard 390–440 window. At D=240 these become +1003 and −14 ppm. The apparent precision is sensitive to retarded age. With the common ages 80–100 after D/c and the five-point derivative, both distances give +228 ppm W and −202 ppm M. Corresponding uniform Q_obs values agree between distances within 6×10⁻⁷. At W launch factors .25, .5 and 1.25 the matched residuals are +.804%, +.637% and −.370%. Subtracting the pulse cannot make charge proportional to retained energy across these preparations.

In the layered .04 runs the matched residuals are +.164–.167% W and +.356–.358% M. These are comparable to the launch costs of the omitted corrector. Substituting the smooth energy and smoothing the derivative leaves residuals within .08%, but neither operation measures which material modes carry away energy. The .08 reversed W data give R=.0782 at 200 and .0600 at 240 instead of about .0124. That directional estimate fails the distance check and should be discarded as an energy estimator. The rightward W runs are much more stable.

## Why the weak limit retains a deficit

There is an explicit smooth-limit prediction requiring no calibration to evolved signals. Consider small, spatially radial, compact, mean-free initial data in the homogeneous theory. Take the coefficient of amplitude squared before taking the far-field limit. Use s=x/c and let τ=t−|s|. Diagonalize L/8. Each positive eigenvalue μ supplies a free Klein–Gordon field u with frequency ω=√(μ+|k|²) in these coordinates. Expanding the scalar equation gives the source μu² summed over those modes. There are no mixed terms in this basis. Let dE_μ(k) be their quadratic energy measure in the s coordinates. Then after τ exceeds the initial support radius in s,

    Q_infinity / Q_E = Σ_μ ∫ (1−β²) atanh(β)/β dE_μ(k) / Σ_μ ∫ dE_μ(k),
    β=|k|/ω.

The factor tends to one at zero momentum and decreases to zero at large momentum. Its low-speed expansion starts at 1−2β²/3. Thus a positive mass gap and a well-defined wave cone do not by themselves enforce equality.

To derive this, the outgoing coefficient of the retarded Green function in direction z is (1/4π)∫ f(τ+s_z,s) d³s. For the radial nonnegative quadratic source the formula follows directly from the radial wave equation. At detector radius R the integral for RH is half the integral of r f(t,r) over t≥0 and |τ−t|≤r≤2R+τ−t, tending monotonically to the integral with no upper radial restriction. Angular integration on the null plane gives exactly this last expression. If τ exceeds the support radius then the backward free solution has no support on the negative-time part of that plane by finite propagation speed. One may therefore use the complete free solution there.

Write its positive-frequency part with complex amplitude a(k) in unitary Fourier normalization and add its conjugate. Restriction to t=τ+s_z changes k_z to k_z−ω with positive Jacobian 1−k_z/ω. The image is strictly negative, disjoint from the conjugate half. Parseval on that plane gives ∫μu²=2∫μ|a|²/(1−k_z/ω). The ordinary spatial energy is 2∫ω²|a|². Angular averaging for radial data produces atanh(β)/β. The argument applies first to smooth compact data and extends by energy approximation since μ/[ω²(1−k_z/ω)]≤2. Zero initial neutral displacement and velocity are essential. At nonzero amplitude subsequent evolution can redistribute these modes.

### Independent CPU check

[radial.py](radial.py) uses a radial sine transform of r u and r u_t, doubling the transform domain at spacing .04. [radial.cpp](radial.cpp) evolves the full nonlinear 125-component theory separately on 0≤s≤525 with a fourth-order radial stencil, even origin and leapfrog. The outer boundary lies beyond the smooth support through t=330. At amplitude .001, detector s=170 and age τ=150, exceeding the initial support 96/c≈134.69, the measured ratios are

| profile | mode prediction | dt=.1 | dt=.05 | dt=.025 | quadratic time extrapolation |
|---|---:|---:|---:|---:|---:|
| W | .99140571 | .99162465 | .99146023 | .99141913 | .99140543 |
| M | .98086899 | .98109352 | .98092397 | .98088160 | .98086747 |

The radial spacing here is .5. The simulated denominator is the measured volume energy averaged over t=80–100, within one ppm of the small-amplitude quadratic estimate at the finest step. The radiated fractions through the run are only 1.38×10⁻⁸ and 3.39×10⁻⁸. The remaining finite-radius, amplitude and discretization errors are not bounded by extrapolation.

At unit launches the same independent solver with ds=.5 and dt=.05 gives Q_obs=.888031 W and 1.449569 M at matched ages 80–100, close to the empty uniform probes .888006 and 1.449600. Its directly integrated S/E−1 over t=80–100 is −1.305% W and −4.060% M. The measured endpoint ΔA/(20E) gives −1.310% and −4.065%. The identity residual falls from 203 and 192 ppm at ds=1, dt=.1 to 51 and 48 ppm on refinement. These results illustrate the distinction between a time-dependent integrated source and a retarded signal. Neither an exact stationary source law nor universal equivalence for arbitrary bodies follows from the finite runs.

Run `sh replay.sh` here. [Protocol](protocol.md) and numerical output (`results.txt`) include the refinement and sensitivity checks.
