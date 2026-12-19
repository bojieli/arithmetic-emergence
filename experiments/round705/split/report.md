# R705 · A neutral impulse distinguishes matter and scalar speeds

**The measured translation discriminates a 10% change of matter speed while the incident scalar speed stays fixed.** At matter speed .9 the two translation slopes are .81337 and .81161 per unit impulse. At 1.1 they become 1.20398 and 1.20771. The raw variance centroid alone discriminates these alternatives. A calculation including the inertia of the exterior scalar field predicts the fitted translation across six cases with RMS error .000192, compared with .003041 using bare matter speed squared and .160767 predicting unit response. A reversing pulse also gives the predicted negative recoil to within .00142.

The speed split is introduced explicitly. The test supplies a way to detect that modification in the smooth theory. It does not derive a common speed or imply that these splits preserve every native symmetry.

## What changes

Use the assumed canonical 3+1 smooth orig equations from [R697](../../round697/passive/report.md), the same quartic U and the same unit kinetic inertia, but replace the spatial stiffness by

    B = P₀ + c²(1−P₀),      X_tt = B ΔX − F(X),      F=∇U.

P₀ projects onto the uniform internal mean. It commutes with permutations but generally breaks independent component sign flips for c≠1. It acts across the full internal cell. The uniform positive vacuum is fixed throughout. The vacuum scalar wave remains at unit speed, and every internally orthogonal branch has characteristic speed c. This changes a propagation coefficient outside the potential. A changed finite-momentum group velocity from a mass gap is a different effect.

[A and B](../../round466/native/report.md) are the R466 clocks at frequencies .394591845 and .407. Re-solve their four-harmonic preparation at each c. Harmonic zero has one uniform component of stiffness one and four orthogonal components of stiffness c². Nonzero harmonics through order four are orthogonal to the mean. Use the original h=.25 cell-centered solver on a ball of radius 500 with the modified radial operator and matched outgoing ghost factors. Keep outgoing taper and temporal launch as in R466. The c=1 control recovers R697.

At .9 a direct Newton step sequence starting from A at 1 converged to a different solution. Before trajectory tests I designated continuation in steps of .02 as the primary A family and kept both sets of predictions. The alternate solution has a second harmonic peak .06558 versus .01771 on the continued branch. Its omitted harmonic and dissipative residual is larger. This matters for interpretation.

## Prior prediction

Use time averages and untruncated space in the idealization of localized periodic matter at rest. Write T, G₀, Gm and U for kinetic, uniform scalar gradient, internal gradient **without stiffness**, and potential energies, with derivative terms carrying 1/2. Put G=G₀+c²Gm. The [R670](../../round670/boundary/report.md) virial and quartic arguments continue to hold for this B since the mean is its unit eigenvector. At vacuum amplitude one,

    3T−G−3U=0,     2T−2G=4U−Q,
    Q = E = 2T+2G/3.

Q is integrated scalar source. No boost law appears in this identity.

For an exactly stationary cell mean, the following dipole solves the equation linearized about a full evolving radial rest field X,

    δX = −t ∂zX − z X_t/c².

Indeed the linearized operator applied to it gives 2(B/c²−1)∂zX_t. Only the oscillatory uniform mode can leave a defect. This is an infinitesimal traveling perturbation. The split PDE has no common Lorentz symmetry. A constant translation can be added independently.

For unit velocity take the first variation of integrated momentum −∫⟨X_t ∂zX⟩. The t terms integrate to zero as total spatial derivatives. The remaining terms are ∫⟨(∂zX)²⟩ plus

    ∫⟨X_t² + z (X_tt ∂zX + X_t ∂zX_t)⟩ / c².

The z term is a time derivative and vanishes in the period average, with a finite-radius cutoff taken before averaging. Thus spherical symmetry gives

    I=2T/c² + 2(G₀+Gm)/3 = E/c² + (1−1/c²) 2G₀/3.

The original Newtonian scalar prescription is force −Q∇ρ, with conventional unit-response acceleration obtained by setting I=Q. Here the force is unchanged, but the moving tangent has a different inertia. For an integrated incident gradient −1 the predicted velocity and time tilt are

    f = 2G₀/(3E),    α = Q/I = c²/[1+(c²−1)f],    tilt = α/c².

As f increases the result shifts toward one. The pure matter estimate c² neglects scalar gradient energy. For forecasts, take Q=4π times the asymptotic deficit coefficient of the isolated profile and E=Q, and integrate the static zero harmonic gradient including the analytic exterior 1/r tail. The fractions f are .02325, .02310, .02299 for A and .00940, .00937, .00934 for B at increasing c. No kicks or trajectories entered predictions.txt (`predictions.txt`).

The premises are stronger than the numerical preparations. The approximate solutions radiate and develop higher harmonics. The argument relates an integrated impulse to translation provided the moving component carries that momentum. It does not prove this for an arbitrary wave or a transient. No exact periodicity or asymptotic velocity is assumed in the numerical measurement.

## Direct measurements

Evolve the full radial reference and its first-order dipole under B, keeping the detached free neutral wave of R697 with unit integrated negative gradient at the center, half-width 50 centered at t=310. For a stationary source its integrated force equals Q. No translation or tilt enters the driven launch. Use a smooth aperture centered at 120 and measure t=640…820. R697 gives details of the centroid and least-squares decomposition onto the independently evaluated centered fields −x_r and −r x_t. The two coefficients vary independently at every sample. The slope of the first gives translation. The mean of the second is labeled tilt. Its value was not tied to the speed in this fit. The last column below is a diagnostic inferred speed.

| Clock | c | α | Raw centroid slope | Translation slope | Predicted tilt | Tilt | √(slope/tilt) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | .9 | .813594 | .814166 | .813374 | 1.004437 | 1.005086 | .899587 |
| A | 1 | 1 | 1.000453 | .999721 | 1 | 1.000547 | .999587 |
| A | 1.1 | 1.204186 | 1.204554 | 1.203982 | .995195 | .995612 | 1.099677 |
| B | .9 | .811449 | .810813 | .811606 | 1.001790 | 1.001621 | .900162 |
| B | 1 | 1 | .999203 | 1.000146 | 1 | .999922 | 1.000112 |
| B | 1.1 | 1.207632 | 1.206303 | 1.207715 | .998043 | .998072 | 1.100021 |

At h=1 dt=.0625 the largest translation discrepancy is .000280 and the largest tilt discrepancy .000650. Taking h=.5 dt=.03125 gives .000375 and .000555. The primary A−B translation differences are +.001768, −.000425 and −.003732 compared with predicted +.002144, zero and −.003445. Subtracting the measured equal-speed offset leaves changes +.002193 and −.003307. These are smaller effects than the overall change of recoil, but the signs and scales are resolved here. Profile and pulse dependence limit more precise interpretation.

### Momentum and controls

Use the [R697](../../round697/passive/report.md) momentum of the field after subtracting the incident solution. In the shell term replace G·D by G·BD, where G is the radial slope and D the dipole radial derivative plus twice the dipole divided by radius. Use the corresponding stiffness in the gradient energy. The divergence source remains the scalar source times the angle-averaged negative incident gradient. Independent control runs start with the initial traveling tangent and its derivative instead of an applied pulse. Their unit translation slopes err by under .000083 and their mean tilts differ from 1/c² by under .000101.

As a separate check compare the momentum at t=820 in the driven run with that in the moving tangent control at the same time. This comparison avoids attributing missing aperture energy to the object. With h=1 and dt=.0625 the six ratios in table order are .813752, 1.000154, 1.204342, .811521, 1.000086 and 1.207735. The maximum deviation from α is .000159 at both R120 and R160. Dividing impulse by initial tangent momentum without the shell correction misses by as much as .00660. The driven momentum balance closes within 72 ppm of mean aperture energy on the primary mesh and within 19 ppm at h=.5 dt=.03125.

At fixed h=1 halving dt moves the translation slope by at most .000153. Then halving h moves it by at most .000035. Enlarging R120 to R160 on the original mesh moves the translation slope by under .000008 and the centroid slope by up to .000800. Doubling the half-width to 100, keeping the start at 260, shifts measured translation by at most .000354 and the maximum error rises to .000624. The wider pulse also has a later center, and the latest contribution at R160 extends past the start of the velocity window.

The separate direct A .9 branch has predicted α=.812960 and primary measured .810678, a larger discrepancy of .00228. The momentum budget there misses by .00108 of E on the primary mesh. Refinement improves that balance to .000068, while the slope remains .810733. This less steady branch limits the accuracy of the stationary translation model.

## Reversal

After the first single-wave runs had begun, append another wave of identical profile centered at 610 and weight a. The resulting first-order computation tests an independent time history, and linear superposition holds at this order. Point motion predicts late velocity (1+a)α, tilt (1+a)α/c² and position (810+510a)α at t=1120. Use h=1 dt=.0625, R120 and fit late speeds at 940–1120. These are signed predictions, with no fitted latency.

| Clock | c | a=−1 slope | a=−2 predicted slope | a=−2 slope | Predicted final position a=−2 | Final position |
|---|---:|---:|---:|---:|---:|---:|
| A | .9 | .001192 | −.813594 | −.812176 | −170.855 | −171.063 |
| A | 1 | .000978 | −1 | −.998742 | −210 | −210.416 |
| A | 1.1 | .000627 | −1.204186 | −1.203358 | −252.879 | −253.617 |
| B | .9 | −.000427 | −.811449 | −.812036 | −170.404 | −170.523 |
| B | 1 | −.000247 | −1 | −1.000394 | −210 | −210.234 |
| B | 1.1 | −.000040 | −1.207632 | −1.207756 | −253.603 | −254.016 |

Positions and velocities throughout are derivatives per unit perturbation. A value above one does not represent a finite superluminal flight. The zero-net-impulse control leaves a displacement within .143 of 300α. Reversal returns the opposite fitted velocity within .00142 but position can still miss by .74. The result tests a small-signal response over a finite interval. It cannot demonstrate universality across independent changes to kinetic inertia, sign-preserving nonlinear stiffness, or other unobserved matter sectors.

## Reproduction

Run `sh replay.sh` from round705/split with clang++ and the round408 clocks Python environment. The scripts reuse R466's balance and profile data and derive both C++ programs from the R697 solver. results.txt (`results.txt`) gives all single-wave measurements, with width −1 denoting moving controls. compare.txt (`compare.txt`) gives the cross-checks. pair.txt (`pair.txt`) contains the two-pulse results. The R697 harmonic observables are measured internally in the simulation. This setup assumes access to resolved profiles in space and time.

A complete replay regenerated both results.txt and pair.txt byte for byte. The harmonic solution arrays are reproducible and omitted from the compact archive.
